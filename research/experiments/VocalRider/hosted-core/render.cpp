// Actual pinned Vocal Rider core and headroom guard, standalone research adapter.
#include "VocalRiderCore.h"
#include "VocalRiderHeadroomGuard.h"
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <algorithm>
int main(int argc,char** argv) {
    if(argc!=4) return 2;
    int sr=std::atoi(argv[1]), ch=std::atoi(argv[2]);
    float amount=std::strtof(argv[3],nullptr);
    if(sr<8000||sr>192000||ch<1||ch>2||!std::isfinite(amount)||amount<0||amount>1) return 2;
    const int lag=std::max(1,int(std::lround(sr*0.05)));
    cipi::dsp::VocalRiderCore rider;
    cipi::dsp::VocalRiderHeadroomGuard guard;
    rider.prepare(sr); guard.prepare(sr,lag);
    std::vector<float> delay(lag*ch,0.f), frame(ch);
    int pos=0;
    auto emit=[&](){
        float peak=0;
        for(float x:frame){if(!std::isfinite(x))return false;peak=std::max(peak,std::abs(x));}
        float g=guard.process(peak,1.f,rider.processSample(peak,amount));
        if(!std::isfinite(g))return false;
        float linear=std::pow(10.f,g/20.f);
        for(int c=0;c<ch;++c){
            float y=delay[pos*ch+c]*linear;
            delay[pos*ch+c]=frame[c];
            if(!std::isfinite(y))return false;
            std::cout.write(reinterpret_cast<const char*>(&y),sizeof(y));
        }
        pos=(pos+1)%lag;
        return bool(std::cout);
    };
    int count=0;
    while(std::cin.read(reinterpret_cast<char*>(frame.data()),sizeof(float)*ch)){
        if(++count>sr*5||!emit())return 3;
    }
    if(std::cin.gcount()!=0||!std::cin.eof()||count==0)return 3;
    std::fill(frame.begin(),frame.end(),0.f);
    for(int i=0;i<lag;++i)if(!emit())return 3;
    return 0;
}

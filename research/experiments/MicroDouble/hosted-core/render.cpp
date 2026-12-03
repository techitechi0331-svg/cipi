// Pinned actual portable Doubler core; unquantized output measurement.
#include "DspCore.h"
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <algorithm>
int main(int argc,char**argv){
    if(argc!=4)return 2;
    int sr=std::atoi(argv[1]),bs=std::atoi(argv[2]);
    float amount=std::strtof(argv[3],nullptr);
    if(sr<8000||sr>192000||bs<1||bs>2048||!std::isfinite(amount)||amount<0||amount>1)return 2;
    std::vector<float> x;float v;
    while(std::cin.read(reinterpret_cast<char*>(&v),sizeof(v))){
        if(!std::isfinite(v)||x.size()>=size_t(sr*4))return 3;
        x.push_back(v);
    }
    if(std::cin.gcount()!=0||!std::cin.eof()||x.empty())return 3;
    vdsp::DoublerEngine engine;
    engine.prepare(sr,bs);engine.setDoubleAmount(amount);
    int latency=engine.getLatencySamples();
    if(latency<0||latency>sr)return 3;
    std::cerr<<latency<<"\n";
    x.resize(x.size()+latency+int(std::ceil(.08*sr)),0.f);
    std::vector<float> l(bs),r(bs);
    for(size_t pos=0;pos<x.size();pos+=bs){
        int n=int(std::min(size_t(bs),x.size()-pos));
        engine.process(x.data()+pos,nullptr,1,l.data(),r.data(),n);
        for(int i=0;i<n;++i){
            if(!std::isfinite(l[i])||!std::isfinite(r[i]))return 4;
            std::cout.write(reinterpret_cast<const char*>(&l[i]),sizeof(float));
            std::cout.write(reinterpret_cast<const char*>(&r[i]),sizeof(float));
        }
    }
    return std::cout?0:4;
}

// Actual portable raw string model; no pickup, cable, amplifier or hardware claim.
#include "PhysicalModel/Audio/PhysicalRealismString.h"
#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <vector>
int main() {
    std::cout << "rate,midi,energy,peak,early_rms,late_rms,repeat_error,energy_linearity_error,clear_peak,pass\n";
    std::cout << std::setprecision(12);
    bool all=true;
    for(int sr : {44100,48000,96000,192000})
    for(int note : {40,45,50,55,59,64,86})
    for(double energy : {.15,.5,.9}) {
        vg::PhysicalRealismString a,b,c;
        a.prepare(sr); b.prepare(sr); c.prepare(sr);
        a.pluck(note,energy); b.pluck(note,energy); c.pluck(note,.5);
        double peak=0,early=0,late=0,repeat=0,linear=0,clear=0;
        int n=2*sr,w=sr/10;
        bool finite=true;
        for(int i=0;i<n;++i) {
            double x=a.process(),y=b.process(),z=c.process();
            finite=finite&&std::isfinite(x)&&std::isfinite(y)&&std::isfinite(z);
            peak=std::max(peak,std::abs(x));
            repeat=std::max(repeat,std::abs(x-y));
            linear=std::max(linear,std::abs(x-z*energy/.5));
            if(i<w)early+=x*x;
            if(i>=n-w)late+=x*x;
        }
        early=std::sqrt(early/w);late=std::sqrt(late/w);
        a.clear();
        for(int i=0;i<256;++i)clear=std::max(clear,std::abs(double(a.process())));
        // Linear scaling follows from fixed excitation and identical model parameters;
        // it is a baseline characterization, not a requirement on future nonlinear models.
        bool pass=finite&&peak>1e-6&&peak<=1.0&&early>1e-6&&late<early&&repeat==0&&linear<=2e-6&&clear==0&&!a.active();
        all=all&&pass;
        std::cout<<sr<<','<<note<<','<<energy<<','<<peak<<','<<early<<','<<late<<','<<repeat<<','<<linear<<','<<clear<<','<<int(pass)<<'\n';
    }
    return all?0:1;
}

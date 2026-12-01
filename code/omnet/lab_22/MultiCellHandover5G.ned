// Experiment 22: Mobility and Handover in a Multi-Cell 5G/LTE Network
// Course: ITA03 - Mobile Computing LAB | Author: K. Showkath Ali (192324224)
package mobilecomputing.lab22;

import simu5g.nodes.NR.gNodeB;
import simu5g.nodes.NR.NRUe;
import simu5g.nodes.Upf;
import simu5g.world.radio.LteChannelControl;
import inet.networklayer.configurator.ipv4.Ipv4NetworkConfigurator;
import simu5g.common.carrierAggregation.CarrierAggregation;

network MultiCellHandover5G
{
    parameters:
        int numUe = default(1);
        @display("bgb=1200,700");
    submodules:
        channelControl: LteChannelControl {
            @display("p=80,60");
        }
        configurator: Ipv4NetworkConfigurator {
            @display("p=80,140");
        }
        carrierAggregation: CarrierAggregation {
            @display("p=80,220");
        }
        upf: Upf {
            @display("p=600,100");
        }
        gNB1: gNodeB {
            @display("p=300,350");
        }
        gNB2: gNodeB {
            @display("p=600,350");
        }
        gNB3: gNodeB {
            @display("p=900,350");
        }
        ue[numUe]: NRUe {
            @display("p=180,450");
        }
    connections allowunconnected:
        upf.pppg++ <--> Eth10G <--> gNB1.ppp;
        upf.pppg++ <--> Eth10G <--> gNB2.ppp;
        upf.pppg++ <--> Eth10G <--> gNB3.ppp;
        gNB1.x2++ <--> Eth10G <--> gNB2.x2++;
        gNB2.x2++ <--> Eth10G <--> gNB3.x2++;
}

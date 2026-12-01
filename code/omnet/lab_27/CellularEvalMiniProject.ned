// Experiment 27: Mini Project - Performance Evaluation of a Cellular Network
// Course: ITA03 - Mobile Computing LAB | Author: K. Showkath Ali (192324224)
package mobilecomputing.lab27;

import simu5g.nodes.NR.gNodeB;
import simu5g.nodes.NR.NRUe;
import simu5g.nodes.Upf;
import simu5g.world.radio.LteChannelControl;
import inet.networklayer.configurator.ipv4.Ipv4NetworkConfigurator;
import inet.node.inet.StandardHost;

network CellularEvalMiniProject
{
    parameters:
        int numUes = default(20);
        @display("bgb=1200,800");
    submodules:
        channelControl: LteChannelControl {
            @display("p=70,60");
        }
        configurator: Ipv4NetworkConfigurator {
            @display("p=70,130");
        }
        remoteServer: StandardHost {
            @display("p=600,60");
        }
        upf: Upf {
            @display("p=600,170");
        }
        gNB_Central: gNodeB {
            @display("p=600,390");
        }
        gNB_East: gNodeB {
            @display("p=920,390");
        }
        gNB_West: gNodeB {
            @display("p=280,390");
        }
        ue[numUes]: NRUe {
            @display("i=device/cellphone");
        }
    connections allowunconnected:
        remoteServer.pppg++ <--> Eth10G <--> upf.filterGate;
        upf.pppg++ <--> Eth10G <--> gNB_Central.ppp;
        upf.pppg++ <--> Eth10G <--> gNB_East.ppp;
        upf.pppg++ <--> Eth10G <--> gNB_West.ppp;
        gNB_West.x2++ <--> Eth10G <--> gNB_Central.x2++;
        gNB_Central.x2++ <--> Eth10G <--> gNB_East.x2++;
}

// Experiment 24: Mobile IP and Mobility Signaling (Home Agent, Foreign Agent, Correspondent Node)
// Course: ITA03 - Mobile Computing LAB | Author: K. Showkath Ali (192324224)
package mobilecomputing.lab24;

import inet.node.inet.Router;
import inet.node.inet.StandardHost;
import inet.node.inet.WirelessHost;
import inet.node.wireless.AccessPoint;
import inet.networklayer.configurator.ipv4.Ipv4NetworkConfigurator;
import inet.physicallayer.wireless.ieee80211.packetlevel.Ieee80211ScalarRadioMedium;

network MobileIPNetwork
{
    parameters:
        @display("bgb=1100,650");
    submodules:
        configurator: Ipv4NetworkConfigurator {
            @display("p=80,60");
        }
        radioMedium: Ieee80211ScalarRadioMedium {
            @display("p=80,140");
        }
        correspondentNode: StandardHost {
            @display("p=550,80");
        }
        internetRouter: Router {
            @display("p=550,210");
        }
        homeAgent: Router {
            @display("p=260,300");
        }
        foreignAgent: Router {
            @display("p=840,300");
        }
        homeAP: AccessPoint {
            @display("p=260,440");
        }
        foreignAP: AccessPoint {
            @display("p=840,440");
        }
        mobileNode: WirelessHost {
            @display("p=260,540");
        }
    connections:
        correspondentNode.ethg++ <--> Eth100M <--> internetRouter.ethg++;
        internetRouter.ethg++ <--> Eth100M <--> homeAgent.ethg++;
        internetRouter.ethg++ <--> Eth100M <--> foreignAgent.ethg++;
        homeAgent.ethg++ <--> Eth100M <--> homeAP.ethg++;
        foreignAgent.ethg++ <--> Eth100M <--> foreignAP.ethg++;
}

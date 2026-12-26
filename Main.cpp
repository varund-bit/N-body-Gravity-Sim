#include <iostream>
#include <string>
#include <vector>
#include <cstdlib>
#include <ctime>
#include <cmath>
using namespace std;
struct bodies{
   long double mass, x, y, ax, ay, vx, vy, radius;
};
double dist(long double, long double, long double, long double);
double f;
const long double g = 6.67430e-20L;
const double theta = 0.6;
int main() {
    double r;
    double f;
    double a1;
    double a2;
    bodies sun;
    bodies earth;
    sun.radius = 696340;
    earth.radius = 6371;
    sun.mass = 1.988475 * pow(10, 30);
    earth.mass = 5.9722 * pow(10, 24);
    sun.x = 0;
    sun.y = 0;
    earth.x = 149600000;
    earth.y = 0;
    sun.vx = 0;
    sun.vy = 0;
    earth.vx = 0;
    earth.vy = 29.78; //km per s
    sun.ay = 0;
    earth.ay = 0;
    r = dist(sun.x, sun.y, earth.x, earth.y);
    f = g * ((earth.mass*sun.mass)/pow(r,2));
    double dt = 1;
    int tmp = 1;

    while (r > sun.radius + earth.radius)
    {
        
        f = g * ((earth.mass * sun.mass) / pow(r, 2));

        sun.ax = f / sun.mass;
        earth.ax = f / earth.mass;

        sun.vx += sun.ax * dt;
        earth.vx -= earth.ax * dt;

        sun.x += sun.vx * dt;
        earth.x += earth.vx * dt;

        r = dist(sun.x, sun.y, earth.x, earth.y);

        cout << r << " "<< tmp <<  endl;

        tmp++;
    }
    cout << "coll" << endl;

    return 0;
}
double dist(long double x1, long double y1, long double x2, long double y2)
{
    double r;
    r = sqrt(pow((x2-x1), 2) + pow(y2-y1 , 2));
    return r;

}

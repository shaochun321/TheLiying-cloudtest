#include "osdi.h"
#include <dlfcn.h>
int main(int argc,char **argv){
 void *lib=dlopen(argv[1],RTLD_LAZY);
 if(!lib)return 1;
 OsdiDescriptor *d=dlsym(lib,"OSDI_DESCRIPTORS");
 if(!d)return 2;
 printf("%s %u %u\n",d->name,d->num_params,d->num_opvars);
 for(int i=0;i<d->num_opvars;i++){
 OsdiParamOpvar p=d->param_opvar[d->num_params+i];
 printf("%s %s %s\n",p.name[0],p.units,p.description);
 }
}

# -*- coding: utf-8 -*-

import empro.toolkit.adv as adv

def main():
	path=r"D:/ADS/btlmdttt/yes_wrk"
	lib=r"yes_lib"
	subst=r"yes_lib/substrate1.subst"
	substlib=r"yes_lib"
	substname=r"substrate1"
	cell=r"cell_1_para"
	view=r"layout"
	libS3D=r"simulation/yes_lib/cell_1_para/_3%D%Viewer/proj_libS3D.xml"
	varDictionary={}
	exprDictionary={}
	adv.loadDesign(path=path, lib=lib, subst=subst, substlib=substlib, substname=substname, cell=cell, view=view, libS3D=libS3D, var_dict=varDictionary, expr_dict=exprDictionary)

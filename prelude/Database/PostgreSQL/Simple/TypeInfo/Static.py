#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10af2517

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Database/PostgreSQL/Simple/TypeInfo/Static.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.TypeInfo.Static: the types that every PostgreSQL
database has, so that nothing needs to be looked up for them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Oid  #7 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo.Types import Array  #8 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo.Types import Basic  #8 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo.Types import Range  #8 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo.Types import TypeInfo  #8 (line in Coconut source)
from prelude.Data.Map import lookup  #14 (line in Coconut source)


#: the names of Haskell's constants, except that an array of ranges is
#: array_int4rangeOid rather than _int4rangeOid

boolOid = Oid(16)  #20 (line in Coconut source)
byteaOid = Oid(17)  #21 (line in Coconut source)
charOid = Oid(18)  #22 (line in Coconut source)
nameOid = Oid(19)  #23 (line in Coconut source)
int8Oid = Oid(20)  #24 (line in Coconut source)
int2Oid = Oid(21)  #25 (line in Coconut source)
int4Oid = Oid(23)  #26 (line in Coconut source)
regprocOid = Oid(24)  #27 (line in Coconut source)
textOid = Oid(25)  #28 (line in Coconut source)
oidOid = Oid(26)  #29 (line in Coconut source)
tidOid = Oid(27)  #30 (line in Coconut source)
xidOid = Oid(28)  #31 (line in Coconut source)
cidOid = Oid(29)  #32 (line in Coconut source)
xmlOid = Oid(142)  #33 (line in Coconut source)
pointOid = Oid(600)  #34 (line in Coconut source)
lsegOid = Oid(601)  #35 (line in Coconut source)
pathOid = Oid(602)  #36 (line in Coconut source)
boxOid = Oid(603)  #37 (line in Coconut source)
polygonOid = Oid(604)  #38 (line in Coconut source)
lineOid = Oid(628)  #39 (line in Coconut source)
cidrOid = Oid(650)  #40 (line in Coconut source)
float4Oid = Oid(700)  #41 (line in Coconut source)
float8Oid = Oid(701)  #42 (line in Coconut source)
unknownOid = Oid(705)  #43 (line in Coconut source)
circleOid = Oid(718)  #44 (line in Coconut source)
moneyOid = Oid(790)  #45 (line in Coconut source)
macaddrOid = Oid(829)  #46 (line in Coconut source)
inetOid = Oid(869)  #47 (line in Coconut source)
bpcharOid = Oid(1042)  #48 (line in Coconut source)
varcharOid = Oid(1043)  #49 (line in Coconut source)
dateOid = Oid(1082)  #50 (line in Coconut source)
timeOid = Oid(1083)  #51 (line in Coconut source)
timestampOid = Oid(1114)  #52 (line in Coconut source)
timestamptzOid = Oid(1184)  #53 (line in Coconut source)
intervalOid = Oid(1186)  #54 (line in Coconut source)
timetzOid = Oid(1266)  #55 (line in Coconut source)
bitOid = Oid(1560)  #56 (line in Coconut source)
varbitOid = Oid(1562)  #57 (line in Coconut source)
numericOid = Oid(1700)  #58 (line in Coconut source)
refcursorOid = Oid(1790)  #59 (line in Coconut source)
recordOid = Oid(2249)  #60 (line in Coconut source)
voidOid = Oid(2278)  #61 (line in Coconut source)
array_recordOid = Oid(2287)  #62 (line in Coconut source)
regprocedureOid = Oid(2202)  #63 (line in Coconut source)
regoperOid = Oid(2203)  #64 (line in Coconut source)
regoperatorOid = Oid(2204)  #65 (line in Coconut source)
regclassOid = Oid(2205)  #66 (line in Coconut source)
regtypeOid = Oid(2206)  #67 (line in Coconut source)
uuidOid = Oid(2950)  #68 (line in Coconut source)
jsonOid = Oid(114)  #69 (line in Coconut source)
jsonbOid = Oid(3802)  #70 (line in Coconut source)
int2vectorOid = Oid(22)  #71 (line in Coconut source)
oidvectorOid = Oid(30)  #72 (line in Coconut source)
array_xmlOid = Oid(143)  #73 (line in Coconut source)
array_jsonOid = Oid(199)  #74 (line in Coconut source)
array_lineOid = Oid(629)  #75 (line in Coconut source)
array_cidrOid = Oid(651)  #76 (line in Coconut source)
array_circleOid = Oid(719)  #77 (line in Coconut source)
array_moneyOid = Oid(791)  #78 (line in Coconut source)
array_boolOid = Oid(1000)  #79 (line in Coconut source)
array_byteaOid = Oid(1001)  #80 (line in Coconut source)
array_charOid = Oid(1002)  #81 (line in Coconut source)
array_nameOid = Oid(1003)  #82 (line in Coconut source)
array_int2Oid = Oid(1005)  #83 (line in Coconut source)
array_int2vectorOid = Oid(1006)  #84 (line in Coconut source)
array_int4Oid = Oid(1007)  #85 (line in Coconut source)
array_regprocOid = Oid(1008)  #86 (line in Coconut source)
array_textOid = Oid(1009)  #87 (line in Coconut source)
array_tidOid = Oid(1010)  #88 (line in Coconut source)
array_xidOid = Oid(1011)  #89 (line in Coconut source)
array_cidOid = Oid(1012)  #90 (line in Coconut source)
array_oidvectorOid = Oid(1013)  #91 (line in Coconut source)
array_bpcharOid = Oid(1014)  #92 (line in Coconut source)
array_varcharOid = Oid(1015)  #93 (line in Coconut source)
array_int8Oid = Oid(1016)  #94 (line in Coconut source)
array_pointOid = Oid(1017)  #95 (line in Coconut source)
array_lsegOid = Oid(1018)  #96 (line in Coconut source)
array_pathOid = Oid(1019)  #97 (line in Coconut source)
array_boxOid = Oid(1020)  #98 (line in Coconut source)
array_float4Oid = Oid(1021)  #99 (line in Coconut source)
array_float8Oid = Oid(1022)  #100 (line in Coconut source)
array_polygonOid = Oid(1027)  #101 (line in Coconut source)
array_oidOid = Oid(1028)  #102 (line in Coconut source)
array_macaddrOid = Oid(1040)  #103 (line in Coconut source)
array_inetOid = Oid(1041)  #104 (line in Coconut source)
array_timestampOid = Oid(1115)  #105 (line in Coconut source)
array_dateOid = Oid(1182)  #106 (line in Coconut source)
array_timeOid = Oid(1183)  #107 (line in Coconut source)
array_timestamptzOid = Oid(1185)  #108 (line in Coconut source)
array_intervalOid = Oid(1187)  #109 (line in Coconut source)
array_numericOid = Oid(1231)  #110 (line in Coconut source)
array_timetzOid = Oid(1270)  #111 (line in Coconut source)
array_bitOid = Oid(1561)  #112 (line in Coconut source)
array_varbitOid = Oid(1563)  #113 (line in Coconut source)
array_refcursorOid = Oid(2201)  #114 (line in Coconut source)
array_regprocedureOid = Oid(2207)  #115 (line in Coconut source)
array_regoperOid = Oid(2208)  #116 (line in Coconut source)
array_regoperatorOid = Oid(2209)  #117 (line in Coconut source)
array_regclassOid = Oid(2210)  #118 (line in Coconut source)
array_regtypeOid = Oid(2211)  #119 (line in Coconut source)
array_uuidOid = Oid(2951)  #120 (line in Coconut source)
array_jsonbOid = Oid(3807)  #121 (line in Coconut source)
int4rangeOid = Oid(3904)  #122 (line in Coconut source)
array_int4rangeOid = Oid(3905)  #123 (line in Coconut source)
numrangeOid = Oid(3906)  #124 (line in Coconut source)
array_numrangeOid = Oid(3907)  #125 (line in Coconut source)
tsrangeOid = Oid(3908)  #126 (line in Coconut source)
array_tsrangeOid = Oid(3909)  #127 (line in Coconut source)
tstzrangeOid = Oid(3910)  #128 (line in Coconut source)
array_tstzrangeOid = Oid(3911)  #129 (line in Coconut source)
daterangeOid = Oid(3912)  #130 (line in Coconut source)
array_daterangeOid = Oid(3913)  #131 (line in Coconut source)
int8rangeOid = Oid(3926)  #132 (line in Coconut source)
array_int8rangeOid = Oid(3927)  #133 (line in Coconut source)


#: types, with the kind that each one is
_BASIC = (  #137 (line in Coconut source)
    (boolOid, "bool", "B"),  #138 (line in Coconut source)
    (byteaOid, "bytea", "U"),  #139 (line in Coconut source)
    (charOid, "char", "S"),  #140 (line in Coconut source)
    (nameOid, "name", "S"),  #141 (line in Coconut source)
    (int8Oid, "int8", "N"),  #142 (line in Coconut source)
    (int2Oid, "int2", "N"),  #143 (line in Coconut source)
    (int4Oid, "int4", "N"),  #144 (line in Coconut source)
    (regprocOid, "regproc", "N"),  #145 (line in Coconut source)
    (textOid, "text", "S"),  #146 (line in Coconut source)
    (oidOid, "oid", "N"),  #147 (line in Coconut source)
    (tidOid, "tid", "U"),  #148 (line in Coconut source)
    (xidOid, "xid", "U"),  #149 (line in Coconut source)
    (cidOid, "cid", "U"),  #150 (line in Coconut source)
    (xmlOid, "xml", "U"),  #151 (line in Coconut source)
    (pointOid, "point", "G"),  #152 (line in Coconut source)
    (lsegOid, "lseg", "G"),  #153 (line in Coconut source)
    (pathOid, "path", "G"),  #154 (line in Coconut source)
    (boxOid, "box", "G"),  #155 (line in Coconut source)
    (polygonOid, "polygon", "G"),  #156 (line in Coconut source)
    (lineOid, "line", "G"),  #157 (line in Coconut source)
    (cidrOid, "cidr", "I"),  #158 (line in Coconut source)
    (float4Oid, "float4", "N"),  #159 (line in Coconut source)
    (float8Oid, "float8", "N"),  #160 (line in Coconut source)
    (unknownOid, "unknown", "X"),  #161 (line in Coconut source)
    (circleOid, "circle", "G"),  #162 (line in Coconut source)
    (moneyOid, "money", "N"),  #163 (line in Coconut source)
    (macaddrOid, "macaddr", "U"),  #164 (line in Coconut source)
    (inetOid, "inet", "I"),  #165 (line in Coconut source)
    (bpcharOid, "bpchar", "S"),  #166 (line in Coconut source)
    (varcharOid, "varchar", "S"),  #167 (line in Coconut source)
    (dateOid, "date", "D"),  #168 (line in Coconut source)
    (timeOid, "time", "D"),  #169 (line in Coconut source)
    (timestampOid, "timestamp", "D"),  #170 (line in Coconut source)
    (timestamptzOid, "timestamptz", "D"),  #171 (line in Coconut source)
    (intervalOid, "interval", "T"),  #172 (line in Coconut source)
    (timetzOid, "timetz", "D"),  #173 (line in Coconut source)
    (bitOid, "bit", "V"),  #174 (line in Coconut source)
    (varbitOid, "varbit", "V"),  #175 (line in Coconut source)
    (numericOid, "numeric", "N"),  #176 (line in Coconut source)
    (refcursorOid, "refcursor", "U"),  #177 (line in Coconut source)
    (recordOid, "record", "P"),  #178 (line in Coconut source)
    (voidOid, "void", "P"),  #179 (line in Coconut source)
    (regprocedureOid, "regprocedure", "N"),  #180 (line in Coconut source)
    (regoperOid, "regoper", "N"),  #181 (line in Coconut source)
    (regoperatorOid, "regoperator", "N"),  #182 (line in Coconut source)
    (regclassOid, "regclass", "N"),  #183 (line in Coconut source)
    (regtypeOid, "regtype", "N"),  #184 (line in Coconut source)
    (uuidOid, "uuid", "U"),  #185 (line in Coconut source)
    (jsonOid, "json", "U"),  #186 (line in Coconut source)
    (jsonbOid, "jsonb", "U"))  #187 (line in Coconut source)

#: types that are made of others, with which one
_RANGES = (  #191 (line in Coconut source)
    (int4rangeOid, "int4range", int4Oid),  #192 (line in Coconut source)
    (numrangeOid, "numrange", numericOid),  #193 (line in Coconut source)
    (tsrangeOid, "tsrange", timestampOid),  #194 (line in Coconut source)
    (tstzrangeOid, "tstzrange", timestamptzOid),  #195 (line in Coconut source)
    (daterangeOid, "daterange", dateOid),  #196 (line in Coconut source)
    (int8rangeOid, "int8range", int8Oid))  #197 (line in Coconut source)

_ARRAYS = (  #200 (line in Coconut source)
    (array_recordOid, "_record", recordOid),  #201 (line in Coconut source)
    (int2vectorOid, "int2vector", int2Oid),  #202 (line in Coconut source)
    (oidvectorOid, "oidvector", oidOid),  #203 (line in Coconut source)
    (array_xmlOid, "_xml", xmlOid),  #204 (line in Coconut source)
    (array_jsonOid, "_json", jsonOid),  #205 (line in Coconut source)
    (array_lineOid, "_line", lineOid),  #206 (line in Coconut source)
    (array_cidrOid, "_cidr", cidrOid),  #207 (line in Coconut source)
    (array_circleOid, "_circle", circleOid),  #208 (line in Coconut source)
    (array_moneyOid, "_money", moneyOid),  #209 (line in Coconut source)
    (array_boolOid, "_bool", boolOid),  #210 (line in Coconut source)
    (array_byteaOid, "_bytea", byteaOid),  #211 (line in Coconut source)
    (array_charOid, "_char", charOid),  #212 (line in Coconut source)
    (array_nameOid, "_name", nameOid),  #213 (line in Coconut source)
    (array_int2Oid, "_int2", int2Oid),  #214 (line in Coconut source)
    (array_int2vectorOid, "_int2vector", int2vectorOid),  #215 (line in Coconut source)
    (array_int4Oid, "_int4", int4Oid),  #216 (line in Coconut source)
    (array_regprocOid, "_regproc", regprocOid),  #217 (line in Coconut source)
    (array_textOid, "_text", textOid),  #218 (line in Coconut source)
    (array_tidOid, "_tid", tidOid),  #219 (line in Coconut source)
    (array_xidOid, "_xid", xidOid),  #220 (line in Coconut source)
    (array_cidOid, "_cid", cidOid),  #221 (line in Coconut source)
    (array_oidvectorOid, "_oidvector", oidvectorOid),  #222 (line in Coconut source)
    (array_bpcharOid, "_bpchar", bpcharOid),  #223 (line in Coconut source)
    (array_varcharOid, "_varchar", varcharOid),  #224 (line in Coconut source)
    (array_int8Oid, "_int8", int8Oid),  #225 (line in Coconut source)
    (array_pointOid, "_point", pointOid),  #226 (line in Coconut source)
    (array_lsegOid, "_lseg", lsegOid),  #227 (line in Coconut source)
    (array_pathOid, "_path", pathOid),  #228 (line in Coconut source)
    (array_boxOid, "_box", boxOid),  #229 (line in Coconut source)
    (array_float4Oid, "_float4", float4Oid),  #230 (line in Coconut source)
    (array_float8Oid, "_float8", float8Oid),  #231 (line in Coconut source)
    (array_polygonOid, "_polygon", polygonOid),  #232 (line in Coconut source)
    (array_oidOid, "_oid", oidOid),  #233 (line in Coconut source)
    (array_macaddrOid, "_macaddr", macaddrOid),  #234 (line in Coconut source)
    (array_inetOid, "_inet", inetOid),  #235 (line in Coconut source)
    (array_timestampOid, "_timestamp", timestampOid),  #236 (line in Coconut source)
    (array_dateOid, "_date", dateOid),  #237 (line in Coconut source)
    (array_timeOid, "_time", timeOid),  #238 (line in Coconut source)
    (array_timestamptzOid, "_timestamptz", timestamptzOid),  #239 (line in Coconut source)
    (array_intervalOid, "_interval", intervalOid),  #240 (line in Coconut source)
    (array_numericOid, "_numeric", numericOid),  #241 (line in Coconut source)
    (array_timetzOid, "_timetz", timetzOid),  #242 (line in Coconut source)
    (array_bitOid, "_bit", bitOid),  #243 (line in Coconut source)
    (array_varbitOid, "_varbit", varbitOid),  #244 (line in Coconut source)
    (array_refcursorOid, "_refcursor", refcursorOid),  #245 (line in Coconut source)
    (array_regprocedureOid, "_regprocedure", regprocedureOid),  #246 (line in Coconut source)
    (array_regoperOid, "_regoper", regoperOid),  #247 (line in Coconut source)
    (array_regoperatorOid, "_regoperator", regoperatorOid),  #248 (line in Coconut source)
    (array_regclassOid, "_regclass", regclassOid),  #249 (line in Coconut source)
    (array_regtypeOid, "_regtype", regtypeOid),  #250 (line in Coconut source)
    (array_uuidOid, "_uuid", uuidOid),  #251 (line in Coconut source)
    (array_jsonbOid, "_jsonb", jsonbOid),  #252 (line in Coconut source)
    (array_int4rangeOid, "_int4range", int4rangeOid),  #253 (line in Coconut source)
    (array_numrangeOid, "_numrange", numrangeOid),  #254 (line in Coconut source)
    (array_tsrangeOid, "_tsrange", tsrangeOid),  #255 (line in Coconut source)
    (array_tstzrangeOid, "_tstzrange", tstzrangeOid),  #256 (line in Coconut source)
    (array_daterangeOid, "_daterange", daterangeOid),  #257 (line in Coconut source)
    (array_int8rangeOid, "_int8range", int8rangeOid))  #258 (line in Coconut source)


def _delimiter(oid: Oid) -> str:  #262 (line in Coconut source)
    return ";" if oid in (boxOid, array_boxOid) else ","  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delimiter)  #262 (line in Coconut source)


_basic: dict[Oid, TypeInfo] = {  #265 (line in Coconut source)
    oid: Basic(oid, category, _delimiter(oid), name) for oid, name, category in _BASIC}  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)

_ranges: dict[Oid, TypeInfo] = {  #269 (line in Coconut source)
    oid: Range(oid, "R", ",", name, _basic[subtype]) for oid, name, subtype in _RANGES}  #270 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)


def _with_array(  #274 (line in Coconut source)
    known: dict[Oid, TypeInfo],  #275 (line in Coconut source)
    given: (_coconut.typing.Tuple[Oid, str, Oid])  #276 (line in Coconut source)
    ) -> dict[Oid, TypeInfo]:  #277 (line in Coconut source)
    oid, name, element = given  #278 (line in Coconut source)
    category = "P" if name == "_record" else "A"  #279 (line in Coconut source)
    return {**known, oid: Array(oid, category, _delimiter(oid), name, known[element])}  #280 (line in Coconut source)


# (some are arrays of arrays, which are after those)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_array)  #274 (line in Coconut source)


_types: dict[Oid, TypeInfo] = reduce(  #284 (line in Coconut source)
    _with_array,  #285 (line in Coconut source)
    _ARRAYS,  #286 (line in Coconut source)
    {**_basic, **_ranges})  #287 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #284 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def staticTypeInfo(oid: Oid) -> Maybe[TypeInfo]:  #291 (line in Coconut source)
    """
    staticTypeInfo :: Oid -> Maybe TypeInfo
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(lookup)(oid, _types)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(staticTypeInfo)  #291 (line in Coconut source)


__all__ = [  #298 (line in Coconut source)
    "boolOid",  #299 (line in Coconut source)
    "byteaOid",  #300 (line in Coconut source)
    "charOid",  #301 (line in Coconut source)
    "nameOid",  #302 (line in Coconut source)
    "int8Oid",  #303 (line in Coconut source)
    "int2Oid",  #304 (line in Coconut source)
    "int4Oid",  #305 (line in Coconut source)
    "regprocOid",  #306 (line in Coconut source)
    "textOid",  #307 (line in Coconut source)
    "oidOid",  #308 (line in Coconut source)
    "tidOid",  #309 (line in Coconut source)
    "xidOid",  #310 (line in Coconut source)
    "cidOid",  #311 (line in Coconut source)
    "xmlOid",  #312 (line in Coconut source)
    "pointOid",  #313 (line in Coconut source)
    "lsegOid",  #314 (line in Coconut source)
    "pathOid",  #315 (line in Coconut source)
    "boxOid",  #316 (line in Coconut source)
    "polygonOid",  #317 (line in Coconut source)
    "lineOid",  #318 (line in Coconut source)
    "cidrOid",  #319 (line in Coconut source)
    "float4Oid",  #320 (line in Coconut source)
    "float8Oid",  #321 (line in Coconut source)
    "unknownOid",  #322 (line in Coconut source)
    "circleOid",  #323 (line in Coconut source)
    "moneyOid",  #324 (line in Coconut source)
    "macaddrOid",  #325 (line in Coconut source)
    "inetOid",  #326 (line in Coconut source)
    "bpcharOid",  #327 (line in Coconut source)
    "varcharOid",  #328 (line in Coconut source)
    "dateOid",  #329 (line in Coconut source)
    "timeOid",  #330 (line in Coconut source)
    "timestampOid",  #331 (line in Coconut source)
    "timestamptzOid",  #332 (line in Coconut source)
    "intervalOid",  #333 (line in Coconut source)
    "timetzOid",  #334 (line in Coconut source)
    "bitOid",  #335 (line in Coconut source)
    "varbitOid",  #336 (line in Coconut source)
    "numericOid",  #337 (line in Coconut source)
    "refcursorOid",  #338 (line in Coconut source)
    "recordOid",  #339 (line in Coconut source)
    "voidOid",  #340 (line in Coconut source)
    "array_recordOid",  #341 (line in Coconut source)
    "regprocedureOid",  #342 (line in Coconut source)
    "regoperOid",  #343 (line in Coconut source)
    "regoperatorOid",  #344 (line in Coconut source)
    "regclassOid",  #345 (line in Coconut source)
    "regtypeOid",  #346 (line in Coconut source)
    "uuidOid",  #347 (line in Coconut source)
    "jsonOid",  #348 (line in Coconut source)
    "jsonbOid",  #349 (line in Coconut source)
    "int2vectorOid",  #350 (line in Coconut source)
    "oidvectorOid",  #351 (line in Coconut source)
    "array_xmlOid",  #352 (line in Coconut source)
    "array_jsonOid",  #353 (line in Coconut source)
    "array_lineOid",  #354 (line in Coconut source)
    "array_cidrOid",  #355 (line in Coconut source)
    "array_circleOid",  #356 (line in Coconut source)
    "array_moneyOid",  #357 (line in Coconut source)
    "array_boolOid",  #358 (line in Coconut source)
    "array_byteaOid",  #359 (line in Coconut source)
    "array_charOid",  #360 (line in Coconut source)
    "array_nameOid",  #361 (line in Coconut source)
    "array_int2Oid",  #362 (line in Coconut source)
    "array_int2vectorOid",  #363 (line in Coconut source)
    "array_int4Oid",  #364 (line in Coconut source)
    "array_regprocOid",  #365 (line in Coconut source)
    "array_textOid",  #366 (line in Coconut source)
    "array_tidOid",  #367 (line in Coconut source)
    "array_xidOid",  #368 (line in Coconut source)
    "array_cidOid",  #369 (line in Coconut source)
    "array_oidvectorOid",  #370 (line in Coconut source)
    "array_bpcharOid",  #371 (line in Coconut source)
    "array_varcharOid",  #372 (line in Coconut source)
    "array_int8Oid",  #373 (line in Coconut source)
    "array_pointOid",  #374 (line in Coconut source)
    "array_lsegOid",  #375 (line in Coconut source)
    "array_pathOid",  #376 (line in Coconut source)
    "array_boxOid",  #377 (line in Coconut source)
    "array_float4Oid",  #378 (line in Coconut source)
    "array_float8Oid",  #379 (line in Coconut source)
    "array_polygonOid",  #380 (line in Coconut source)
    "array_oidOid",  #381 (line in Coconut source)
    "array_macaddrOid",  #382 (line in Coconut source)
    "array_inetOid",  #383 (line in Coconut source)
    "array_timestampOid",  #384 (line in Coconut source)
    "array_dateOid",  #385 (line in Coconut source)
    "array_timeOid",  #386 (line in Coconut source)
    "array_timestamptzOid",  #387 (line in Coconut source)
    "array_intervalOid",  #388 (line in Coconut source)
    "array_numericOid",  #389 (line in Coconut source)
    "array_timetzOid",  #390 (line in Coconut source)
    "array_bitOid",  #391 (line in Coconut source)
    "array_varbitOid",  #392 (line in Coconut source)
    "array_refcursorOid",  #393 (line in Coconut source)
    "array_regprocedureOid",  #394 (line in Coconut source)
    "array_regoperOid",  #395 (line in Coconut source)
    "array_regoperatorOid",  #396 (line in Coconut source)
    "array_regclassOid",  #397 (line in Coconut source)
    "array_regtypeOid",  #398 (line in Coconut source)
    "array_uuidOid",  #399 (line in Coconut source)
    "array_jsonbOid",  #400 (line in Coconut source)
    "int4rangeOid",  #401 (line in Coconut source)
    "array_int4rangeOid",  #402 (line in Coconut source)
    "numrangeOid",  #403 (line in Coconut source)
    "array_numrangeOid",  #404 (line in Coconut source)
    "tsrangeOid",  #405 (line in Coconut source)
    "array_tsrangeOid",  #406 (line in Coconut source)
    "tstzrangeOid",  #407 (line in Coconut source)
    "array_tstzrangeOid",  #408 (line in Coconut source)
    "daterangeOid",  #409 (line in Coconut source)
    "array_daterangeOid",  #410 (line in Coconut source)
    "int8rangeOid",  #411 (line in Coconut source)
    "array_int8rangeOid",  #412 (line in Coconut source)
    "staticTypeInfo"]  #413 (line in Coconut source)

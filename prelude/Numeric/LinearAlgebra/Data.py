#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb35997a2

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Numeric/LinearAlgebra/Data.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
hmatrix's Numeric.LinearAlgebra.Data: vectors and matrices, without the linear algebra.

See Numeric.LinearAlgebra, which has all of this too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.Numeric.LinearAlgebra.Internal.Display import disp  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import dispBlanks  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import dispcf  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import dispDots  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import dispf  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import disps  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import dispShort  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import format_  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import latexFormat  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import loadMatrix  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import loadMatrix_  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import saveMatrix  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Display import vecdisp  #7 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import accum  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import All  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import arctan2  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import asColumn  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import asRow  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import assoc  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import atIndex  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import build  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import C  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import cmap  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import cmod  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import col  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import cols  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import complex_  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import cond  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import conj  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import diag  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import diagBlock  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import diagl  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import diagRect  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Drop  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import dropColumns  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import DropLast  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import dropRows  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import extract  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import extractColumns  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Extractor  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import extractRows  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import find  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import flatten_  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fliprl  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import flipud  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromArray2D  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromBlocks  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromColumns  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromComplex  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromInt  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromList  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromLists  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromRows  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import fromZ  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import I  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import ident_  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import idxs  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import konst  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import linspace  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import matrix  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Matrix  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import maxElement  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import maxIndex  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import minElement  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import minIndex  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Pos  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import PosCyc  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import R  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Range  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import range_  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import remap  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import repmat  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import reshape  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import roundVector  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import row  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import rows  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import scalar  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import size  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import sortIndex  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import sortVector  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import step  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import subMatrix  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import subVector  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Take  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import takeColumns  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import takeDiag  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import TakeLast  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import takeRows  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import takesV  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import toBlocks  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import toBlocksEvery  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import toColumns  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import toComplex  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import toInt  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import toLists  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import toRows  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import toZ  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import tr  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import tr_  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import vector  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Vector  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import vjoin  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import Z  #22 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import _coconut_op_U3e_U3c  #114 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import _coconut_op_U7c_U7c_U7c  #114 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Element import _coconut_op_U3d_U3d_U3d  #114 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Sparse import AssocMatrix  #119 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Sparse import GMatrix  #119 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Sparse import mkDense  #119 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Sparse import mkDiagR  #119 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Sparse import mkSparse  #119 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Sparse import toDense  #119 (line in Coconut source)
from prelude.Numeric.LinearAlgebra.Internal.Util import separable  #127 (line in Coconut source)

__all__ = [  #129 (line in Coconut source)
    "accum",  #130 (line in Coconut source)
    "All",  #131 (line in Coconut source)
    "arctan2",  #132 (line in Coconut source)
    "asColumn",  #133 (line in Coconut source)
    "asRow",  #134 (line in Coconut source)
    "assoc",  #135 (line in Coconut source)
    "AssocMatrix",  #136 (line in Coconut source)
    "atIndex",  #137 (line in Coconut source)
    "build",  #138 (line in Coconut source)
    "C",  #139 (line in Coconut source)
    "cmap",  #140 (line in Coconut source)
    "cmod",  #141 (line in Coconut source)
    "col",  #142 (line in Coconut source)
    "cols",  #143 (line in Coconut source)
    "complex_",  #144 (line in Coconut source)
    "cond",  #145 (line in Coconut source)
    "conj",  #146 (line in Coconut source)
    "diag",  #147 (line in Coconut source)
    "diagBlock",  #148 (line in Coconut source)
    "diagl",  #149 (line in Coconut source)
    "diagRect",  #150 (line in Coconut source)
    "disp",  #151 (line in Coconut source)
    "dispBlanks",  #152 (line in Coconut source)
    "dispcf",  #153 (line in Coconut source)
    "dispDots",  #154 (line in Coconut source)
    "dispf",  #155 (line in Coconut source)
    "disps",  #156 (line in Coconut source)
    "dispShort",  #157 (line in Coconut source)
    "Drop",  #158 (line in Coconut source)
    "dropColumns",  #159 (line in Coconut source)
    "DropLast",  #160 (line in Coconut source)
    "dropRows",  #161 (line in Coconut source)
    "extract",  #162 (line in Coconut source)
    "extractColumns",  #163 (line in Coconut source)
    "Extractor",  #164 (line in Coconut source)
    "extractRows",  #165 (line in Coconut source)
    "find",  #166 (line in Coconut source)
    "flatten_",  #167 (line in Coconut source)
    "fliprl",  #168 (line in Coconut source)
    "flipud",  #169 (line in Coconut source)
    "format_",  #170 (line in Coconut source)
    "fromArray2D",  #171 (line in Coconut source)
    "fromBlocks",  #172 (line in Coconut source)
    "fromColumns",  #173 (line in Coconut source)
    "fromComplex",  #174 (line in Coconut source)
    "fromInt",  #175 (line in Coconut source)
    "fromList",  #176 (line in Coconut source)
    "fromLists",  #177 (line in Coconut source)
    "fromRows",  #178 (line in Coconut source)
    "fromZ",  #179 (line in Coconut source)
    "GMatrix",  #180 (line in Coconut source)
    "I",  #181 (line in Coconut source)
    "ident_",  #182 (line in Coconut source)
    "idxs",  #183 (line in Coconut source)
    "konst",  #184 (line in Coconut source)
    "latexFormat",  #185 (line in Coconut source)
    "linspace",  #186 (line in Coconut source)
    "loadMatrix",  #187 (line in Coconut source)
    "loadMatrix_",  #188 (line in Coconut source)
    "Matrix",  #189 (line in Coconut source)
    "matrix",  #190 (line in Coconut source)
    "maxElement",  #191 (line in Coconut source)
    "maxIndex",  #192 (line in Coconut source)
    "minElement",  #193 (line in Coconut source)
    "minIndex",  #194 (line in Coconut source)
    "mkDense",  #195 (line in Coconut source)
    "mkDiagR",  #196 (line in Coconut source)
    "mkSparse",  #197 (line in Coconut source)
    "Pos",  #198 (line in Coconut source)
    "PosCyc",  #199 (line in Coconut source)
    "R",  #200 (line in Coconut source)
    "Range",  #201 (line in Coconut source)
    "range_",  #202 (line in Coconut source)
    "remap",  #203 (line in Coconut source)
    "repmat",  #204 (line in Coconut source)
    "reshape",  #205 (line in Coconut source)
    "roundVector",  #206 (line in Coconut source)
    "row",  #207 (line in Coconut source)
    "rows",  #208 (line in Coconut source)
    "saveMatrix",  #209 (line in Coconut source)
    "scalar",  #210 (line in Coconut source)
    "separable",  #211 (line in Coconut source)
    "size",  #212 (line in Coconut source)
    "sortIndex",  #213 (line in Coconut source)
    "sortVector",  #214 (line in Coconut source)
    "step",  #215 (line in Coconut source)
    "subMatrix",  #216 (line in Coconut source)
    "subVector",  #217 (line in Coconut source)
    "Take",  #218 (line in Coconut source)
    "takeColumns",  #219 (line in Coconut source)
    "takeDiag",  #220 (line in Coconut source)
    "TakeLast",  #221 (line in Coconut source)
    "takeRows",  #222 (line in Coconut source)
    "takesV",  #223 (line in Coconut source)
    "toBlocks",  #224 (line in Coconut source)
    "toBlocksEvery",  #225 (line in Coconut source)
    "toColumns",  #226 (line in Coconut source)
    "toComplex",  #227 (line in Coconut source)
    "toDense",  #228 (line in Coconut source)
    "toInt",  #229 (line in Coconut source)
    "toLists",  #230 (line in Coconut source)
    "toRows",  #231 (line in Coconut source)
    "toZ",  #232 (line in Coconut source)
    "tr",  #233 (line in Coconut source)
    "tr_",  #234 (line in Coconut source)
    "vecdisp",  #235 (line in Coconut source)
    "vector",  #236 (line in Coconut source)
    "Vector",  #237 (line in Coconut source)
    "vjoin",  #238 (line in Coconut source)
    "Z", "_coconut_op_U3e_U3c", "_coconut_op_U7c_U7c_U7c", "_coconut_op_U3d_U3d_U3d"]  #239 (line in Coconut source)

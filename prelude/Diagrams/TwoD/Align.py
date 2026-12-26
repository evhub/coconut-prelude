#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa94e8d46

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Align.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Align (the diagrams-lib package): putting the origin at the
left, right, top, or bottom of something, or in the middle.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



from prelude.Diagrams.Align import align  #6 (line in Coconut source)
from prelude.Diagrams.Align import alignBy  #6 (line in Coconut source)
from prelude.Diagrams.Align import snug  #6 (line in Coconut source)
from prelude.Diagrams.Align import snugBy  #6 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unit_X  #7 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unit_Y  #7 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unitX  #7 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import unitY  #7 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #10 (line in Coconut source)

@_coconut_tco  #13 (line in Coconut source)
def alignL(x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #10 (line in Coconut source)
    """
    alignL :: (HasOrigin a, Alignable a) => a -> a
    """  #13 (line in Coconut source)
    return _coconut_tail_call_of(align)(unit_X, x)  #14 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignL)  #10 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #17 (line in Coconut source)

@_coconut_tco  #20 (line in Coconut source)
def alignR(x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #17 (line in Coconut source)
    """
    alignR :: (HasOrigin a, Alignable a) => a -> a
    """  #20 (line in Coconut source)
    return _coconut_tail_call_of(align)(unitX, x)  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignR)  #17 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #24 (line in Coconut source)

@_coconut_tco  #27 (line in Coconut source)
def alignT(x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #24 (line in Coconut source)
    """
    alignT :: (HasOrigin a, Alignable a) => a -> a
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(align)(unitY, x)  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignT)  #24 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #31 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def alignB(x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #31 (line in Coconut source)
    """
    alignB :: (HasOrigin a, Alignable a) => a -> a
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(align)(unit_Y, x)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignB)  #31 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def alignTL(x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #38 (line in Coconut source)
    """
    alignTL :: (HasOrigin a, Alignable a) => a -> a
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(alignT)(alignL(x))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignTL)  #38 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def alignTR(x: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #45 (line in Coconut source)
    """
    alignTR :: (HasOrigin a, Alignable a) => a -> a
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(alignT)(alignR(x))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignTR)  #45 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def alignBL(x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #52 (line in Coconut source)
    """
    alignBL :: (HasOrigin a, Alignable a) => a -> a
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(alignB)(alignL(x))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignBL)  #52 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def alignBR(x: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #59 (line in Coconut source)
    """
    alignBR :: (HasOrigin a, Alignable a) => a -> a
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(alignB)(alignR(x))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignBR)  #59 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def snugL(x: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #66 (line in Coconut source)
    """
    snugL :: (HasOrigin a, Alignable a, Traced a) => a -> a
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(snug)(unit_X, x)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snugL)  #66 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def snugR(x: _coconut_typevar_A_9) -> _coconut_typevar_A_9:  #73 (line in Coconut source)
    """
    snugR :: (HasOrigin a, Alignable a, Traced a) => a -> a
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(snug)(unitX, x)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snugR)  #73 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def snugT(x: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #80 (line in Coconut source)
    """
    snugT :: (HasOrigin a, Alignable a, Traced a) => a -> a
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(snug)(unitY, x)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snugT)  #80 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def snugB(x: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #87 (line in Coconut source)
    """
    snugB :: (HasOrigin a, Alignable a, Traced a) => a -> a
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(snug)(unit_Y, x)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snugB)  #87 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def alignX(d: float, x: _coconut_typevar_A_12) -> _coconut_typevar_A_12:  #94 (line in Coconut source)
    """
    alignX :: (HasOrigin a, Alignable a) => n -> a -> a
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(alignBy)(unitX, d, x)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignX)  #94 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def snugX(d: float, x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #101 (line in Coconut source)
    """
    snugX :: (HasOrigin a, Alignable a, Traced a) => n -> a -> a
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(snugBy)(unitX, d, x)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snugX)  #101 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def alignY(d: float, x: _coconut_typevar_A_14) -> _coconut_typevar_A_14:  #108 (line in Coconut source)
    """
    alignY :: (HasOrigin a, Alignable a) => n -> a -> a
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(alignBy)(unitY, d, x)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignY)  #108 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def snugY(d: float, x: _coconut_typevar_A_15) -> _coconut_typevar_A_15:  #115 (line in Coconut source)
    """
    snugY :: (HasOrigin a, Alignable a, Traced a) => n -> a -> a
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(snugBy)(unitY, d, x)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snugY)  #115 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def centerX(x: _coconut_typevar_A_16) -> _coconut_typevar_A_16:  #122 (line in Coconut source)
    """
    centerX :: (HasOrigin a, Alignable a) => a -> a
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(alignBy)(unitX, 0, x)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centerX)  #122 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def centerY(x: _coconut_typevar_A_17) -> _coconut_typevar_A_17:  #129 (line in Coconut source)
    """
    centerY :: (HasOrigin a, Alignable a) => a -> a
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(alignBy)(unitY, 0, x)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centerY)  #129 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def centerXY(x: _coconut_typevar_A_18) -> _coconut_typevar_A_18:  #136 (line in Coconut source)
    """
    centerXY :: (HasOrigin a, Alignable a) => a -> a
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(centerX)(centerY(x))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(centerXY)  #136 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def snugCenterX(x: _coconut_typevar_A_19) -> _coconut_typevar_A_19:  #143 (line in Coconut source)
    """
    snugCenterX :: (HasOrigin a, Alignable a, Traced a) => a -> a
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(snugBy)(unitX, 0, x)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snugCenterX)  #143 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def snugCenterY(x: _coconut_typevar_A_20) -> _coconut_typevar_A_20:  #150 (line in Coconut source)
    """
    snugCenterY :: (HasOrigin a, Alignable a, Traced a) => a -> a
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(snugBy)(unitY, 0, x)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snugCenterY)  #150 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def snugCenterXY(x: _coconut_typevar_A_21) -> _coconut_typevar_A_21:  #157 (line in Coconut source)
    """
    snugCenterXY :: (HasOrigin a, Alignable a, Traced a) => a -> a
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(snugCenterX)(snugCenterY(x))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snugCenterXY)  #157 (line in Coconut source)


__all__ = [  #164 (line in Coconut source)
    "alignL",  #165 (line in Coconut source)
    "alignR",  #166 (line in Coconut source)
    "alignT",  #167 (line in Coconut source)
    "alignB",  #168 (line in Coconut source)
    "alignTL",  #169 (line in Coconut source)
    "alignTR",  #170 (line in Coconut source)
    "alignBL",  #171 (line in Coconut source)
    "alignBR",  #172 (line in Coconut source)
    "snugL",  #173 (line in Coconut source)
    "snugR",  #174 (line in Coconut source)
    "snugT",  #175 (line in Coconut source)
    "snugB",  #176 (line in Coconut source)
    "alignX",  #177 (line in Coconut source)
    "snugX",  #178 (line in Coconut source)
    "alignY",  #179 (line in Coconut source)
    "snugY",  #180 (line in Coconut source)
    "centerX",  #181 (line in Coconut source)
    "centerY",  #182 (line in Coconut source)
    "centerXY",  #183 (line in Coconut source)
    "snugCenterX",  #184 (line in Coconut source)
    "snugCenterY",  #185 (line in Coconut source)
    "snugCenterXY"]  #186 (line in Coconut source)

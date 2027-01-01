#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x576c58fd

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Diagrams/TwoD/Path/Metafont/Combinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Path.Metafont.Combinators (the diagrams-contrib package):
writing METAFONT's paths as expressions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Diagrams.Core.Transform import Vector  #8 (line in Coconut source)
from prelude.Diagrams.Direction import direction  #9 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import CJ  #10 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import MFPathData  #10 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import PathDirDir  #10 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import PathJoin  #10 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import PJ  #10 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import TensionAmt  #10 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Metafont.Types import TJ  #10 (line in Coconut source)
from prelude.Linear.Affine import Point  #19 (line in Coconut source)




if TYPE_CHECKING:  #27 (line in Coconut source)
    def _parts(x: T.Any) -> _coconut.typing.Sequence[T.Any]:  #27 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, MFPathData, 'MFPathData', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
        if _coconut.isinstance(x, MFPathData):  #29 (line in Coconut source)
            parts = _coconut.data_fields_tuple(_coconut.fields_of(MFPathData)(x))[0]  #29 (line in Coconut source)
            return parts  #29 (line in Coconut source)
        return (x,)  #30 (line in Coconut source)


else:  #27 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Sequence[T.Any]'})  #27 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        if not _coconut_match_check_0:  #29 (line in Coconut source)
            if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #29 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, MFPathData if TYPE_CHECKING or _coconut_type(MFPathData) is _coconut_type else _coconut_checkable(MFPathData)):  #29 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, MFPathData, 'MFPathData', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #29 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_1[0]  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #29 (line in Coconut source)
                        _coconut_match_check_0 = None  #29 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, MFPathData, 'MFPathData', 1, ())  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #29 (line in Coconut source)

                return parts  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #30 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #30 (line in Coconut source)
                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                    _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                x = _coconut_match_set_name_x  #30 (line in Coconut source)

                return (x,)  #30 (line in Coconut source)



        if not _coconut_match_check_0:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #27 (line in Coconut source)




@_coconut_tco  #33 (line in Coconut source)
def _coconut_op_U2e_U2d(p: _coconut.typing.Union[Point, MFPathData], join: _coconut.typing.Union[PathJoin, MFPathData]) -> MFPathData:  #33 (line in Coconut source)
    """
    (.-) :: P2 n -> MFPathData J n -> MFPathData P n
    -- a point (or the path so far), and how it goes on
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(MFPathData)((*_parts(p), *_parts(join)))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2d)  #33 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _coconut_op_U2d_U2e(join: _coconut.typing.Union[PathJoin, MFPathData], p: _coconut.typing.Union[Point, MFPathData]) -> MFPathData:  #41 (line in Coconut source)
    """
    (-.) :: Join n -> MFPathData P n -> MFPathData J n
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(MFPathData)((*_parts(join), *_parts(p)))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U2e)  #41 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _coconut_op_U2e_U2d_U2d_U2e(p: _coconut.typing.Union[Point, MFPathData], q: _coconut.typing.Union[Point, MFPathData]) -> MFPathData:  #48 (line in Coconut source)
    """
    (.--.) :: P2 n -> MFPathData P n -> MFPathData P n
    -- joins points without saying anything about how
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(MFPathData)((*_parts(p), simpleJoin, *_parts(q)))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2d_U2d_U2e)  #48 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def endpt(p: Point) -> MFPathData:  #56 (line in Coconut source)
    """
    endpt :: P2 n -> MFPathData P n
    -- the last point, which doesn't need this here
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(MFPathData)((p,))  #61 (line in Coconut source)


#: cyclePath :: MFPathData P n
#: -- goes back to the first point
if not TYPE_CHECKING: _coconut_lazy_annotate_def(endpt)  #56 (line in Coconut source)


cyclePath = MFPathData((None,))  #66 (line in Coconut source)

#: simpleJoin :: Join n
simpleJoin = PJ()  #69 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def tension(t: float) -> PathJoin:  #72 (line in Coconut source)
    """
    tension :: n -> Join n
    -- how tight the path is, where 1 is usual, and it has to be at least 3/4
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(tensions)(t, t)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tension)  #72 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def tensions(tl: float, tr: float) -> PathJoin:  #80 (line in Coconut source)
    """
    tensions :: n -> n -> Join n
    -- at the first point, and at the second
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(PJ)(None, TJ(TensionAmt(tl), TensionAmt(tr)), None)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tensions)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def controls(u: Point, v: Point) -> PathJoin:  #88 (line in Coconut source)
    """
    controls :: P2 n -> P2 n -> Join n
    -- a Bézier curve's control points
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(PJ)(None, CJ(u, v), None)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(controls)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def leaving(v: Vector) -> PathJoin:  #96 (line in Coconut source)
    """
    leaving :: V2 n -> Join n
    -- in which direction the path goes at the first point
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(PJ)(PathDirDir(direction(v)), None, None)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaving)  #96 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def arriving(v: Vector) -> PathJoin:  #104 (line in Coconut source)
    """
    arriving :: V2 n -> Join n
    -- in which direction the path goes at the second point
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(PJ)(None, None, PathDirDir(direction(v)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arriving)  #104 (line in Coconut source)


__all__ = ["_coconut_op_U2e_U2d", "_coconut_op_U2d_U2e", "_coconut_op_U2e_U2d_U2d_U2e",  #112 (line in Coconut source)
    "endpt",  #116 (line in Coconut source)
    "cyclePath",  #117 (line in Coconut source)
    "simpleJoin",  #118 (line in Coconut source)
    "tension",  #119 (line in Coconut source)
    "tensions",  #120 (line in Coconut source)
    "controls",  #121 (line in Coconut source)
    "leaving",  #122 (line in Coconut source)
    "arriving"]  #123 (line in Coconut source)

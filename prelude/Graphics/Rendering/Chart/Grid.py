#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x64b21f4b

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Graphics/Rendering/Chart/Grid.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Grid (the Chart package): tables whose columns and
rows are as big as what's in them needs, and share the room that's left.

    gridToRenderable(aboveN([
        besideN([tval(title), tval(legend)]),
        weights((1, 1), tspan(plot, (2, 1))),
    ]))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.foldable import traverse  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import alignFillPoint  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import withTranslation  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import RectSize  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import PickFn  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import Renderable  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import nullPickFn  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import toRenderable  #19 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    Span = _coconut.TypeAliasType("Span", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    Span = _coconut_type_alias('Span', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #24 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    SpaceWeight = _coconut.TypeAliasType("SpaceWeight", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    SpaceWeight = _coconut_type_alias('SpaceWeight', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #25 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Grid: 'Grid[_coconut.typing.Any]'  #28 (line in Coconut source)
class _coconut_union_Grid(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data Grid a
        = Value (a, Span, SpaceWeight)
        | Above (Grid a) (Grid a) Size
        | Beside (Grid a) (Grid a) Size
        | Overlay (Grid a) (Grid a) Size
        | Empty
        | Null
    """  #37 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Grid[_coconut.typing.Any]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Grid[_coconut.typing.Any]]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Value', 'Above', 'Beside', 'Overlay', 'Empty', 'Null')  #28 (line in Coconut source)

    if TYPE_CHECKING:  #46 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Value[_coconut_typevar_A_0], Above[_coconut_typevar_A_0], Beside[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0], Null[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Grid[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #46 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[Value[_coconut_typevar_A_0], Above[_coconut_typevar_A_0], Beside[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0], Null[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
            if _coconut.isinstance(self, Value) or _coconut.isinstance(self, Above) or _coconut.isinstance(self, Beside) or _coconut.isinstance(self, Overlay) or _coconut.isinstance(self, Empty) or _coconut.isinstance(self, Null):  #46 (line in Coconut source)
                pass  #46 (line in Coconut source)
            else:  #46 (line in Coconut source)
                _coconut.match_must_be_total(self)  #46 (line in Coconut source)

    else:  #46 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #46 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #46 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #46 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_span = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_weight = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #48 (line in Coconut source)
                    x = _coconut_sentinel  #48 (line in Coconut source)
                    span = _coconut_sentinel  #48 (line in Coconut source)
                    weight = _coconut_sentinel  #48 (line in Coconut source)
                    func = _coconut_sentinel  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #48 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Value):  #48 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Value and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Value, 'Value', 3)  #48 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #48 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #48 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #48 (line in Coconut source)
                            _coconut_match_set_name_span = _coconut_match_temp_2[1]  #48 (line in Coconut source)
                            _coconut_match_set_name_weight = _coconut_match_temp_2[2]  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    x = _coconut_match_set_name_x  #48 (line in Coconut source)
                    span = _coconut_match_set_name_span  #48 (line in Coconut source)
                    weight = _coconut_match_set_name_weight  #48 (line in Coconut source)
                    func = _coconut_match_set_name_func  #48 (line in Coconut source)

                    return Value(func(x), span, weight)  #48 (line in Coconut source)

            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #49 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #49 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_sentinel  #49 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #49 (line in Coconut source)
                    a = _coconut_sentinel  #49 (line in Coconut source)
                    b = _coconut_sentinel  #49 (line in Coconut source)
                    size = _coconut_sentinel  #49 (line in Coconut source)
                    func = _coconut_sentinel  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #49 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Above):  #49 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Above and _coconut.len(_coconut_match_temp_3) == 3 else _coconut_match_data_fields(_coconut_match_temp_3, Above, 'Above', 3)  #49 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #49 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #49 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_5[0]  #49 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_5[1]  #49 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_5[2]  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    a = _coconut_match_set_name_a  #49 (line in Coconut source)
                    b = _coconut_match_set_name_b  #49 (line in Coconut source)
                    size = _coconut_match_set_name_size  #49 (line in Coconut source)
                    func = _coconut_match_set_name_func  #49 (line in Coconut source)

                    return Above(a.__fmap__(func), b.__fmap__(func), size)  #49 (line in Coconut source)

            if not _coconut_match_check_0:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #50 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #50 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_sentinel  #50 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #50 (line in Coconut source)
                    a = _coconut_sentinel  #50 (line in Coconut source)
                    b = _coconut_sentinel  #50 (line in Coconut source)
                    size = _coconut_sentinel  #50 (line in Coconut source)
                    func = _coconut_sentinel  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Beside):  #50 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Beside and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, Beside, 'Beside', 3)  #50 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7  #50 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #50 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_8[0]  #50 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_8[1]  #50 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_8[2]  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    a = _coconut_match_set_name_a  #50 (line in Coconut source)
                    b = _coconut_match_set_name_b  #50 (line in Coconut source)
                    size = _coconut_match_set_name_size  #50 (line in Coconut source)
                    func = _coconut_match_set_name_func  #50 (line in Coconut source)

                    return Beside(a.__fmap__(func), b.__fmap__(func), size)  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #51 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #51 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_sentinel  #51 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #51 (line in Coconut source)
                    a = _coconut_sentinel  #51 (line in Coconut source)
                    b = _coconut_sentinel  #51 (line in Coconut source)
                    size = _coconut_sentinel  #51 (line in Coconut source)
                    func = _coconut_sentinel  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Overlay):  #51 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Overlay and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, Overlay, 'Overlay', 3)  #51 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_10  #51 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_11[0]  #51 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_11[1]  #51 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_11[2]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    a = _coconut_match_set_name_a  #51 (line in Coconut source)
                    b = _coconut_match_set_name_b  #51 (line in Coconut source)
                    size = _coconut_match_set_name_size  #51 (line in Coconut source)
                    func = _coconut_match_set_name_func  #51 (line in Coconut source)

                    return Overlay(a.__fmap__(func), b.__fmap__(func), size)  #51 (line in Coconut source)

            if not _coconut_match_check_0:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
                if TYPE_CHECKING:  #52 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
                if _coconut_match_args_len == 2:  #52 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Empty):  #52 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Empty and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Empty, 'Empty', 0)  #52 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_0 = True  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)

                    return Empty()  #52 (line in Coconut source)

            if not _coconut_match_check_0:  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #53 (line in Coconut source)
                if TYPE_CHECKING:  #53 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                if _coconut_match_args_len == 2:  #53 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Null):  #53 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Null and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, Null, 'Null', 0)  #53 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)

                    return Null()  #53 (line in Coconut source)


            if _coconut_match_check_0 is False:  #46 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




    if TYPE_CHECKING:  #55 (line in Coconut source)
        @_coconut_tco  #55 (line in Coconut source)
        def __toRenderable__(self: _coconut.typing.Union[Value[_coconut_typevar_A_0], Above[_coconut_typevar_A_0], Beside[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0], Null[_coconut_typevar_A_0]]) -> Renderable[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        @_coconut_tco  #55 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Renderable[T.Any]'}, classdict=_coconut.locals())  #56 (line in Coconut source)
        def __toRenderable__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #55 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #55 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #55 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
            if not _coconut_match_check_1:  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_set_name_grid = _coconut_sentinel  #57 (line in Coconut source)
                    grid = _coconut_sentinel  #57 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("grid" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("grid")  #57 (line in Coconut source)
                    _coconut_match_set_name_grid = _coconut_match_temp_16  #57 (line in Coconut source)
                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                        _coconut_match_check_1 = True  #57 (line in Coconut source)
                if _coconut_match_check_1:  #57 (line in Coconut source)
                    grid = _coconut_match_set_name_grid  #57 (line in Coconut source)

                    return _coconut_tail_call_of(gridToRenderable)(grid.__fmap__(toRenderable))  #57 (line in Coconut source)



            if _coconut_match_check_1 is False:  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toRenderable__:', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #28 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Grid'))(_coconut_union_Grid)  #28 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut.typing.Tuple['_coconut_typevar_A_0', 'Span', 'SpaceWeight'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __match_args__ = ('value', 'span', 'weight')  #38 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0', span: 'Span', weight: 'SpaceWeight'):  #38 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def span(self) -> 'Span':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def weight(self) -> 'SpaceWeight':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut.typing.NamedTuple("Value", [("value", '_coconut_typevar_A_0'), ("span", 'Span'), ("weight", 'SpaceWeight')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class Value(_coconut_union_Grid[_coconut_typevar_A_0], _coconut_data_fields_Value[_coconut_typevar_A_0], _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('value', 'span', 'weight')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        value: _coconut_typevar_A_0  #38 (line in Coconut source)
        span: Span  #38 (line in Coconut source)
        weight: SpaceWeight  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, span, weight,) = _coconut.data_field_getters(3)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'span', 'weight'))  #38 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Above(_coconut.typing.Tuple['Grid[_coconut_typevar_A_0]', 'Grid[_coconut_typevar_A_0]', '(_coconut.typing.Tuple[int, int])'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('top', 'bottom', 'size')  #39 (line in Coconut source)
        def __new__(cls, top: 'Grid[_coconut_typevar_A_0]', bottom: 'Grid[_coconut_typevar_A_0]', size: '(_coconut.typing.Tuple[int, int])'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def top(self) -> 'Grid[_coconut_typevar_A_0]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def bottom(self) -> 'Grid[_coconut_typevar_A_0]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def size(self) -> '(_coconut.typing.Tuple[int, int])':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Above(_coconut.typing.NamedTuple("Above", [("top", 'Grid[_coconut_typevar_A_0]'), ("bottom", 'Grid[_coconut_typevar_A_0]'), ("size", '(_coconut.typing.Tuple[int, int])')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Above(_coconut_union_Grid[_coconut_typevar_A_0], _coconut_data_fields_Above[_coconut_typevar_A_0], _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('top', 'bottom', 'size')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        top: Grid[_coconut_typevar_A_0]  #39 (line in Coconut source)
        bottom: Grid[_coconut_typevar_A_0]  #39 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int])  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (top, bottom, size,) = _coconut.data_field_getters(3)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('top', 'bottom', 'size'))  #39 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_Beside(_coconut.typing.Tuple['Grid[_coconut_typevar_A_0]', 'Grid[_coconut_typevar_A_0]', '(_coconut.typing.Tuple[int, int])'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __match_args__ = ('left', 'right', 'size')  #40 (line in Coconut source)
        def __new__(cls, left: 'Grid[_coconut_typevar_A_0]', right: 'Grid[_coconut_typevar_A_0]', size: '(_coconut.typing.Tuple[int, int])'):  #40 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def left(self) -> 'Grid[_coconut_typevar_A_0]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def right(self) -> 'Grid[_coconut_typevar_A_0]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def size(self) -> '(_coconut.typing.Tuple[int, int])':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_Beside(_coconut.typing.NamedTuple("Beside", [("left", 'Grid[_coconut_typevar_A_0]'), ("right", 'Grid[_coconut_typevar_A_0]'), ("size", '(_coconut.typing.Tuple[int, int])')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class Beside(_coconut_union_Grid[_coconut_typevar_A_0], _coconut_data_fields_Beside[_coconut_typevar_A_0], _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('left', 'right', 'size')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        left: Grid[_coconut_typevar_A_0]  #40 (line in Coconut source)
        right: Grid[_coconut_typevar_A_0]  #40 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int])  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right, size,) = _coconut.data_field_getters(3)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right', 'size'))  #40 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_Overlay(_coconut.typing.Tuple['Grid[_coconut_typevar_A_0]', 'Grid[_coconut_typevar_A_0]', '(_coconut.typing.Tuple[int, int])'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
        __match_args__ = ('over', 'under', 'size')  #41 (line in Coconut source)
        def __new__(cls, over: 'Grid[_coconut_typevar_A_0]', under: 'Grid[_coconut_typevar_A_0]', size: '(_coconut.typing.Tuple[int, int])'):  #41 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def over(self) -> 'Grid[_coconut_typevar_A_0]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def under(self) -> 'Grid[_coconut_typevar_A_0]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def size(self) -> '(_coconut.typing.Tuple[int, int])':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_Overlay(_coconut.typing.NamedTuple("Overlay", [("over", 'Grid[_coconut_typevar_A_0]'), ("under", 'Grid[_coconut_typevar_A_0]'), ("size", '(_coconut.typing.Tuple[int, int])')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
class Overlay(_coconut_union_Grid[_coconut_typevar_A_0], _coconut_data_fields_Overlay[_coconut_typevar_A_0], _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('over', 'under', 'size')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        over: Grid[_coconut_typevar_A_0]  #41 (line in Coconut source)
        under: Grid[_coconut_typevar_A_0]  #41 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int])  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (over, under, size,) = _coconut.data_field_getters(3)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('over', 'under', 'size'))  #41 (line in Coconut source)
class Empty(_coconut_union_Grid[_coconut_typevar_A_0], _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class Null(_coconut_union_Grid[_coconut_typevar_A_0], _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    Grid = _coconut.typing.Union[Value[_coconut_typevar_A_0], Above[_coconut_typevar_A_0], Beside[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0], Null[_coconut_typevar_A_0]]  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_Grid.__union_variants__ = (Value, Above, Beside, Overlay, Empty, Null)  #28 (line in Coconut source)
    _coconut_union_Grid.__union__ = _coconut_union_Grid  #28 (line in Coconut source)
    Grid = _coconut_union_Grid  #28 (line in Coconut source)

if TYPE_CHECKING:  #60 (line in Coconut source)
    def _size_of(grid: Grid) -> (_coconut.typing.Tuple[int, int]):  #60 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #60 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(grid: Grid) -> None:  #60 (line in Coconut source)
        if _coconut.isinstance(grid, Null) or _coconut.isinstance(grid, Empty) or _coconut.isinstance(grid, Value) or _coconut.isinstance(grid, Above) or _coconut.isinstance(grid, Beside) or _coconut.isinstance(grid, Overlay):  #60 (line in Coconut source)
            pass  #60 (line in Coconut source)
        else:  #60 (line in Coconut source)
            _coconut.match_must_be_total(grid)  #60 (line in Coconut source)

else:  #60 (line in Coconut source)
    @_coconut_match_params('1 grid', {"grid": 'Grid', "return": '(_coconut.typing.Tuple[int, int])'})  #60 (line in Coconut source)
    def _size_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #60 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_2:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Null):  #62 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Null and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, Null, 'Null', 0)  #62 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_2 = True  #62 (line in Coconut source)
            if _coconut_match_check_2:  #62 (line in Coconut source)

                return (0, 0)  #62 (line in Coconut source)

        if not _coconut_match_check_2:  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Empty):  #63 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Empty and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, Empty, 'Empty', 0)  #63 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_2 = True  #63 (line in Coconut source)
            if _coconut_match_check_2:  #63 (line in Coconut source)

                return (1, 1)  #63 (line in Coconut source)

        if not _coconut_match_check_2:  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Value):  #64 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Value and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, Value, 'Value', 3)  #64 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_2 = True  #64 (line in Coconut source)
            if _coconut_match_check_2:  #64 (line in Coconut source)

                return (1, 1)  #64 (line in Coconut source)

        if not _coconut_match_check_2:  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_sentinel  #65 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #65 (line in Coconut source)
                size = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_2 = True  #65 (line in Coconut source)
            if _coconut_match_check_2:  #65 (line in Coconut source)
                _coconut_match_check_2 = False  #65 (line in Coconut source)
                if not _coconut_match_check_2:  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, Above):  #65 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Above and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, Above, 'Above', 3)  #65 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #65 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_24[2]  #65 (line in Coconut source)
                            _coconut_match_check_2 = True  #65 (line in Coconut source)
                    if _coconut_match_check_2:  #65 (line in Coconut source)
                        size = _coconut_match_set_name_size  #65 (line in Coconut source)

                if not _coconut_match_check_2:  #65 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Beside):  #65 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Beside and _coconut.len(_coconut_match_temp_25) == 3 else _coconut_match_data_fields(_coconut_match_temp_25, Beside, 'Beside', 3)  #65 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #65 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_26[2]  #65 (line in Coconut source)
                            _coconut_match_check_2 = True  #65 (line in Coconut source)
                    if _coconut_match_check_2:  #65 (line in Coconut source)
                        size = _coconut_match_set_name_size  #65 (line in Coconut source)

                if not _coconut_match_check_2:  #65 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_23  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Overlay):  #65 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Overlay and _coconut.len(_coconut_match_temp_27) == 3 else _coconut_match_data_fields(_coconut_match_temp_27, Overlay, 'Overlay', 3)  #65 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #65 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_28[2]  #65 (line in Coconut source)
                            _coconut_match_check_2 = True  #65 (line in Coconut source)
                    if _coconut_match_check_2:  #65 (line in Coconut source)
                        size = _coconut_match_set_name_size  #65 (line in Coconut source)


            if _coconut_match_check_2:  #65 (line in Coconut source)

                return size  #65 (line in Coconut source)



        if _coconut_match_check_2 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _size_of:', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




def width(grid: Grid) -> int:  #68 (line in Coconut source)
    """
    width :: Grid a -> Int
    -- its number of columns
    """  #72 (line in Coconut source)
    return _size_of(grid)[0]  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(width)  #68 (line in Coconut source)


def height(grid: Grid) -> int:  #76 (line in Coconut source)
    """
    height :: Grid a -> Int
    """  #79 (line in Coconut source)
    return _size_of(grid)[1]  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(height)  #76 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #83 (line in Coconut source)

def tval(x: _coconut_typevar_A_1) -> Grid[_coconut_typevar_A_1]:  #83 (line in Coconut source)
    """
    tval :: a -> Grid a
    -- one cell, which only gets as much room as it needs (see weights)
    """  #87 (line in Coconut source)
    return Value(x, (1, 1), (0, 0))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tval)  #83 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #91 (line in Coconut source)

def tspan(x: _coconut_typevar_A_2, span: Span) -> Grid[_coconut_typevar_A_2]:  #91 (line in Coconut source)
    """
    tspan :: a -> Span -> Grid a
    -- one cell that goes on over others
    """  #95 (line in Coconut source)
    return Value(x, span, (1, 1))  #96 (line in Coconut source)


#: empty :: Grid a
#: -- one cell, with nothing in it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(tspan)  #91 (line in Coconut source)


empty: Grid[T.Any] = Empty()  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)

#: nullt :: Grid a
#: -- without any cells
nullt: Grid[T.Any] = Null()  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


if TYPE_CHECKING:  #108 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #108 (line in Coconut source)
    def above(a: Grid[_coconut_typevar_A_3], b: Grid[_coconut_typevar_A_3]) -> Grid[_coconut_typevar_A_3]:  #108 (line in Coconut source)
        """
    above :: Grid a -> Grid a -> Grid a
    (./.) = above
    """  #108 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    @_coconut_match_params('0 a, b')  #108 (line in Coconut source)
    def above(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
        """
    above :: Grid a -> Grid a -> Grid a
    (./.) = above
    """  #108 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #108 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #108 (line in Coconut source)
        if not _coconut_match_check_3:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #114 (line in Coconut source)
                b = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Null):  #114 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Null and _coconut.len(_coconut_match_temp_29) == 0 else _coconut_match_data_fields(_coconut_match_temp_29, Null, 'Null', 0)  #114 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_30  #114 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_3 = True  #114 (line in Coconut source)
            if _coconut_match_check_3:  #114 (line in Coconut source)
                b = _coconut_match_set_name_b  #114 (line in Coconut source)

                return b  #114 (line in Coconut source)

        if not _coconut_match_check_3:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #115 (line in Coconut source)
                a = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Null):  #115 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Null and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, Null, 'Null', 0)  #115 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_3 = True  #115 (line in Coconut source)
            if _coconut_match_check_3:  #115 (line in Coconut source)
                a = _coconut_match_set_name_a  #115 (line in Coconut source)

                return a  #115 (line in Coconut source)

        if not _coconut_match_check_3:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #116 (line in Coconut source)
                a = _coconut_sentinel  #116 (line in Coconut source)
                b = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #116 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #116 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_34  #116 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_35  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_3 = True  #116 (line in Coconut source)
            if _coconut_match_check_3:  #116 (line in Coconut source)
                a = _coconut_match_set_name_a  #116 (line in Coconut source)
                b = _coconut_match_set_name_b  #116 (line in Coconut source)

                return Above(a, b, (max(width(a), width(b)), height(a) + height(b)))  #116 (line in Coconut source)



        if _coconut_match_check_3 is False:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def above[A]:', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)




if TYPE_CHECKING:  #119 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #119 (line in Coconut source)
    def beside(a: Grid[_coconut_typevar_A_4], b: Grid[_coconut_typevar_A_4]) -> Grid[_coconut_typevar_A_4]:  #119 (line in Coconut source)
        """
    beside :: Grid a -> Grid a -> Grid a
    (.|.) = beside
    """  #119 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_match_params('0 a, b')  #119 (line in Coconut source)
    def beside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    beside :: Grid a -> Grid a -> Grid a
    (.|.) = beside
    """  #119 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #119 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #119 (line in Coconut source)
        if not _coconut_match_check_4:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #125 (line in Coconut source)
                b = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Null):  #125 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Null and _coconut.len(_coconut_match_temp_36) == 0 else _coconut_match_data_fields(_coconut_match_temp_36, Null, 'Null', 0)  #125 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_37  #125 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_4 = True  #125 (line in Coconut source)
            if _coconut_match_check_4:  #125 (line in Coconut source)
                b = _coconut_match_set_name_b  #125 (line in Coconut source)

                return b  #125 (line in Coconut source)

        if not _coconut_match_check_4:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #126 (line in Coconut source)
                a = _coconut_sentinel  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Null):  #126 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Null and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, Null, 'Null', 0)  #126 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_4 = True  #126 (line in Coconut source)
            if _coconut_match_check_4:  #126 (line in Coconut source)
                a = _coconut_match_set_name_a  #126 (line in Coconut source)

                return a  #126 (line in Coconut source)

        if not _coconut_match_check_4:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #127 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #127 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #127 (line in Coconut source)
                a = _coconut_sentinel  #127 (line in Coconut source)
                b = _coconut_sentinel  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #127 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #127 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_41  #127 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_42  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_4 = True  #127 (line in Coconut source)
            if _coconut_match_check_4:  #127 (line in Coconut source)
                a = _coconut_match_set_name_a  #127 (line in Coconut source)
                b = _coconut_match_set_name_b  #127 (line in Coconut source)

                return Beside(a, b, (width(a) + width(b), max(height(a), height(b))))  #127 (line in Coconut source)



        if _coconut_match_check_4 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def beside[A]:', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




if TYPE_CHECKING:  #130 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #130 (line in Coconut source)
    def overlay(a: Grid[_coconut_typevar_A_5], b: Grid[_coconut_typevar_A_5]) -> Grid[_coconut_typevar_A_5]:  #130 (line in Coconut source)
        """
    overlay :: Grid a -> Grid a -> Grid a
    -- the first is on top
    """  #130 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    @_coconut_match_params('0 a, b')  #130 (line in Coconut source)
    def overlay(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """
    overlay :: Grid a -> Grid a -> Grid a
    -- the first is on top
    """  #130 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #130 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #130 (line in Coconut source)
        if not _coconut_match_check_5:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #136 (line in Coconut source)
                b = _coconut_sentinel  #136 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #136 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Null):  #136 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Null and _coconut.len(_coconut_match_temp_43) == 0 else _coconut_match_data_fields(_coconut_match_temp_43, Null, 'Null', 0)  #136 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_44  #136 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_5 = True  #136 (line in Coconut source)
            if _coconut_match_check_5:  #136 (line in Coconut source)
                b = _coconut_match_set_name_b  #136 (line in Coconut source)

                return b  #136 (line in Coconut source)

        if not _coconut_match_check_5:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #137 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #137 (line in Coconut source)
                a = _coconut_sentinel  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Null):  #137 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Null and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, Null, 'Null', 0)  #137 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_5 = True  #137 (line in Coconut source)
            if _coconut_match_check_5:  #137 (line in Coconut source)
                a = _coconut_match_set_name_a  #137 (line in Coconut source)

                return a  #137 (line in Coconut source)

        if not _coconut_match_check_5:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #138 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #138 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #138 (line in Coconut source)
                a = _coconut_sentinel  #138 (line in Coconut source)
                b = _coconut_sentinel  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #138 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #138 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_48  #138 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_49  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_5 = True  #138 (line in Coconut source)
            if _coconut_match_check_5:  #138 (line in Coconut source)
                a = _coconut_match_set_name_a  #138 (line in Coconut source)
                b = _coconut_match_set_name_b  #138 (line in Coconut source)

                return Overlay(a, b, (max(width(a), width(b)), max(height(a), height(b))))  #138 (line in Coconut source)



        if _coconut_match_check_5 is False:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def overlay[A]:', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)




@_coconut_tco  #141 (line in Coconut source)
def _coconut_op_U2e_U7c_U2e(a: Grid, b: Grid) -> Grid:  #141 (line in Coconut source)
    return _coconut_tail_call_of(beside)(a, b)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U2e)  #141 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _coconut_op_U2e_U2f_U2e(a: Grid, b: Grid) -> Grid:  #144 (line in Coconut source)
    return _coconut_tail_call_of(above)(a, b)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2f_U2e)  #144 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #147 (line in Coconut source)

def aboveN(grids: _coconut.typing.Iterable[Grid[_coconut_typevar_A_6]]) -> Grid[_coconut_typevar_A_6]:  #147 (line in Coconut source)
    """
    aboveN :: [Grid a] -> Grid a
    """  #150 (line in Coconut source)
    return reduce(above, grids, nullt)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aboveN)  #147 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #154 (line in Coconut source)

def besideN(grids: _coconut.typing.Iterable[Grid[_coconut_typevar_A_7]]) -> Grid[_coconut_typevar_A_7]:  #154 (line in Coconut source)
    """
    besideN :: [Grid a] -> Grid a
    """  #157 (line in Coconut source)
    return reduce(beside, grids, nullt)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(besideN)  #154 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def wideAbove(x: _coconut_typevar_A_8, grid: Grid[_coconut_typevar_A_8]) -> Grid[_coconut_typevar_A_8]:  #161 (line in Coconut source)
    """
    wideAbove :: a -> Grid a -> Grid a
    -- with something above all of its columns
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(above)(Value(x, (width(grid), 1), (0, 0)), grid)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wideAbove)  #161 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def aboveWide(grid: Grid[_coconut_typevar_A_9], x: _coconut_typevar_A_9) -> Grid[_coconut_typevar_A_9]:  #169 (line in Coconut source)
    """
    aboveWide :: Grid a -> a -> Grid a
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(above)(grid, Value(x, (width(grid), 1), (0, 0)))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aboveWide)  #169 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def tallBeside(x: _coconut_typevar_A_10, grid: Grid[_coconut_typevar_A_10]) -> Grid[_coconut_typevar_A_10]:  #176 (line in Coconut source)
    """
    tallBeside :: a -> Grid a -> Grid a
    -- with something to the left of all of its rows
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(beside)(Value(x, (1, height(grid)), (0, 0)), grid)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tallBeside)  #176 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def besideTall(grid: Grid[_coconut_typevar_A_11], x: _coconut_typevar_A_11) -> Grid[_coconut_typevar_A_11]:  #184 (line in Coconut source)
    """
    besideTall :: Grid a -> a -> Grid a
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(beside)(grid, Value(x, (1, height(grid)), (0, 0)))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(besideTall)  #184 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def fullOverlayUnder(x: _coconut_typevar_A_12, grid: Grid[_coconut_typevar_A_12]) -> Grid[_coconut_typevar_A_12]:  #191 (line in Coconut source)
    """
    fullOverlayUnder :: a -> Grid a -> Grid a
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(grid, tspan(x, _size_of(grid)))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullOverlayUnder)  #191 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def fullOverlayOver(x: _coconut_typevar_A_13, grid: Grid[_coconut_typevar_A_13]) -> Grid[_coconut_typevar_A_13]:  #198 (line in Coconut source)
    """
    fullOverlayOver :: a -> Grid a -> Grid a
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(tspan(x, _size_of(grid)), grid)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullOverlayOver)  #198 (line in Coconut source)


if TYPE_CHECKING:  #205 (line in Coconut source)
    _coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #205 (line in Coconut source)
    def weights(weight: SpaceWeight, grid: Grid[_coconut_typevar_A_14]) -> Grid[_coconut_typevar_A_14]:  #205 (line in Coconut source)
        """
    weights :: SpaceWeight -> Grid a -> Grid a
    -- how much of the width and height that's left each cell gets
    """  #205 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    @_coconut_match_params('0 weight, grid', {"weight": 'SpaceWeight'})  #205 (line in Coconut source)
    def weights(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
        """
    weights :: SpaceWeight -> Grid a -> Grid a
    -- how much of the width and height that's left each cell gets
    """  #205 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #205 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        if not _coconut_match_check_6:  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_sentinel  #211 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #211 (line in Coconut source)
                _coconut_match_set_name_span = _coconut_sentinel  #211 (line in Coconut source)
                weight = _coconut_sentinel  #211 (line in Coconut source)
                x = _coconut_sentinel  #211 (line in Coconut source)
                span = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("weight" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_match_args[0]  #211 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Value):  #211 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Value and _coconut.len(_coconut_match_temp_50) == 3 else _coconut_match_data_fields(_coconut_match_temp_50, Value, 'Value', 3)  #211 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_51[0]  #211 (line in Coconut source)
                        _coconut_match_set_name_span = _coconut_match_temp_51[1]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_6 = True  #211 (line in Coconut source)
            if _coconut_match_check_6:  #211 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #211 (line in Coconut source)
                x = _coconut_match_set_name_x  #211 (line in Coconut source)
                span = _coconut_match_set_name_span  #211 (line in Coconut source)

                return Value(x, span, weight)  #211 (line in Coconut source)

        if not _coconut_match_check_6:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #212 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #212 (line in Coconut source)
                weight = _coconut_sentinel  #212 (line in Coconut source)
                a = _coconut_sentinel  #212 (line in Coconut source)
                b = _coconut_sentinel  #212 (line in Coconut source)
                size = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("weight" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Above):  #212 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is Above and _coconut.len(_coconut_match_temp_52) == 3 else _coconut_match_data_fields(_coconut_match_temp_52, Above, 'Above', 3)  #212 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_53[0]  #212 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_53[1]  #212 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_53[2]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_6 = True  #212 (line in Coconut source)
            if _coconut_match_check_6:  #212 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #212 (line in Coconut source)
                a = _coconut_match_set_name_a  #212 (line in Coconut source)
                b = _coconut_match_set_name_b  #212 (line in Coconut source)
                size = _coconut_match_set_name_size  #212 (line in Coconut source)

                return Above(weights(weight, a), weights(weight, b), size)  #212 (line in Coconut source)

        if not _coconut_match_check_6:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #213 (line in Coconut source)
                weight = _coconut_sentinel  #213 (line in Coconut source)
                a = _coconut_sentinel  #213 (line in Coconut source)
                b = _coconut_sentinel  #213 (line in Coconut source)
                size = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("weight" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Beside):  #213 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is Beside and _coconut.len(_coconut_match_temp_54) == 3 else _coconut_match_data_fields(_coconut_match_temp_54, Beside, 'Beside', 3)  #213 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_55[0]  #213 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_55[1]  #213 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_55[2]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_6 = True  #213 (line in Coconut source)
            if _coconut_match_check_6:  #213 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #213 (line in Coconut source)
                a = _coconut_match_set_name_a  #213 (line in Coconut source)
                b = _coconut_match_set_name_b  #213 (line in Coconut source)
                size = _coconut_match_set_name_size  #213 (line in Coconut source)

                return Beside(weights(weight, a), weights(weight, b), size)  #213 (line in Coconut source)

        if not _coconut_match_check_6:  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #214 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #214 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #214 (line in Coconut source)
                weight = _coconut_sentinel  #214 (line in Coconut source)
                a = _coconut_sentinel  #214 (line in Coconut source)
                b = _coconut_sentinel  #214 (line in Coconut source)
                size = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("weight" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Overlay):  #214 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is Overlay and _coconut.len(_coconut_match_temp_56) == 3 else _coconut_match_data_fields(_coconut_match_temp_56, Overlay, 'Overlay', 3)  #214 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_57[0]  #214 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_57[1]  #214 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_57[2]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_6 = True  #214 (line in Coconut source)
            if _coconut_match_check_6:  #214 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #214 (line in Coconut source)
                a = _coconut_match_set_name_a  #214 (line in Coconut source)
                b = _coconut_match_set_name_b  #214 (line in Coconut source)
                size = _coconut_match_set_name_size  #214 (line in Coconut source)

                return Overlay(weights(weight, a), weights(weight, b), size)  #214 (line in Coconut source)

        if not _coconut_match_check_6:  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #215 (line in Coconut source)
                _coconut_match_set_name_grid = _coconut_sentinel  #215 (line in Coconut source)
                grid = _coconut_sentinel  #215 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("grid" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("grid")  #215 (line in Coconut source)
                _coconut_match_set_name_grid = _coconut_match_temp_58  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_6 = True  #215 (line in Coconut source)
            if _coconut_match_check_6:  #215 (line in Coconut source)
                grid = _coconut_match_set_name_grid  #215 (line in Coconut source)

                return grid  #215 (line in Coconut source)


# Drawing:



        if _coconut_match_check_6 is False:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def weights[A]:', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)




if TYPE_CHECKING:  #221 (line in Coconut source)
    def _cells(x: int, y: int, grid: Grid) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int, Value])]:  #221 (line in Coconut source)
        """Every value, and its column and row."""  #221 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #221 (line in Coconut source)
else:  #221 (line in Coconut source)
    @_coconut_match_params('3 x, y, grid', {"x": 'int', "y": 'int', "grid": 'Grid', "return": '_coconut.typing.Iterable[(_coconut.typing.Tuple[int, int, Value])]'})  #221 (line in Coconut source)
    def _cells(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)
        """Every value, and its column and row."""  #221 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

        if TYPE_CHECKING:  #221 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #221 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #221 (line in Coconut source)
        if not _coconut_match_check_7:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #224 (line in Coconut source)
                _coconut_match_set_name_cell = _coconut_sentinel  #224 (line in Coconut source)
                x = _coconut_sentinel  #224 (line in Coconut source)
                y = _coconut_sentinel  #224 (line in Coconut source)
                cell = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("cell" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #224 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #224 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cell")  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, Value):  #224 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_59  #224 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_60  #224 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_61  #224 (line in Coconut source)
                    if not _coconut_match_kwargs:  #224 (line in Coconut source)
                        _coconut_match_check_7 = True  #224 (line in Coconut source)
            if _coconut_match_check_7:  #224 (line in Coconut source)
                x = _coconut_match_set_name_x  #224 (line in Coconut source)
                y = _coconut_match_set_name_y  #224 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #224 (line in Coconut source)

                return [(x, y, cell),]  #224 (line in Coconut source)

        if not _coconut_match_check_7:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #225 (line in Coconut source)
                x = _coconut_sentinel  #225 (line in Coconut source)
                y = _coconut_sentinel  #225 (line in Coconut source)
                a = _coconut_sentinel  #225 (line in Coconut source)
                b = _coconut_sentinel  #225 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("y" not in _coconut_match_kwargs):  #225 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #225 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_args[1]  #225 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Above):  #225 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is Above and _coconut.len(_coconut_match_temp_62) == 3 else _coconut_match_data_fields(_coconut_match_temp_62, Above, 'Above', 3)  #225 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_63[0]  #225 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_63[1]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_7 = True  #225 (line in Coconut source)
            if _coconut_match_check_7:  #225 (line in Coconut source)
                x = _coconut_match_set_name_x  #225 (line in Coconut source)
                y = _coconut_match_set_name_y  #225 (line in Coconut source)
                a = _coconut_match_set_name_a  #225 (line in Coconut source)
                b = _coconut_match_set_name_b  #225 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _cells(x, y, a), lambda: _cells(x, y + height(a), b))))  #225 (line in Coconut source)

        if not _coconut_match_check_7:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
            if TYPE_CHECKING:  #226 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #226 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #226 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #226 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #226 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #226 (line in Coconut source)
                x = _coconut_sentinel  #226 (line in Coconut source)
                y = _coconut_sentinel  #226 (line in Coconut source)
                a = _coconut_sentinel  #226 (line in Coconut source)
                b = _coconut_sentinel  #226 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("y" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_args[1]  #226 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, Beside):  #226 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Beside and _coconut.len(_coconut_match_temp_64) == 3 else _coconut_match_data_fields(_coconut_match_temp_64, Beside, 'Beside', 3)  #226 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_65[0]  #226 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_65[1]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_7 = True  #226 (line in Coconut source)
            if _coconut_match_check_7:  #226 (line in Coconut source)
                x = _coconut_match_set_name_x  #226 (line in Coconut source)
                y = _coconut_match_set_name_y  #226 (line in Coconut source)
                a = _coconut_match_set_name_a  #226 (line in Coconut source)
                b = _coconut_match_set_name_b  #226 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _cells(x, y, a), lambda: _cells(x + width(a), y, b))))  #226 (line in Coconut source)

        if not _coconut_match_check_7:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
            if TYPE_CHECKING:  #227 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #227 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #227 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #227 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #227 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #227 (line in Coconut source)
                x = _coconut_sentinel  #227 (line in Coconut source)
                y = _coconut_sentinel  #227 (line in Coconut source)
                a = _coconut_sentinel  #227 (line in Coconut source)
                b = _coconut_sentinel  #227 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("y" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_args[1]  #227 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Overlay):  #227 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Overlay and _coconut.len(_coconut_match_temp_66) == 3 else _coconut_match_data_fields(_coconut_match_temp_66, Overlay, 'Overlay', 3)  #227 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_67[0]  #227 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_67[1]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_7 = True  #227 (line in Coconut source)
            if _coconut_match_check_7:  #227 (line in Coconut source)
                x = _coconut_match_set_name_x  #227 (line in Coconut source)
                y = _coconut_match_set_name_y  #227 (line in Coconut source)
                a = _coconut_match_set_name_a  #227 (line in Coconut source)
                b = _coconut_match_set_name_b  #227 (line in Coconut source)

                return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _cells(x, y, a), lambda: _cells(x, y, b))))  #227 (line in Coconut source)

        if not _coconut_match_check_7:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
            if TYPE_CHECKING:  #228 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #228 (line in Coconut source)
            if _coconut_match_args_len == 3:  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_7 = True  #228 (line in Coconut source)
            if _coconut_match_check_7:  #228 (line in Coconut source)

                return []  #228 (line in Coconut source)



        if _coconut_match_check_7 is False:  #221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cells:', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)




class _Tracks(_coconut.typing.NamedTuple("_Tracks", [("sizes", '_coconut.typing.Sequence[float]'), ("weights", '_coconut.typing.Sequence[float]')])):  #231 (line in Coconut source)
    """How big columns (or rows) have to be, and how much they get of what's left."""  #232 (line in Coconut source)

    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('sizes', 'weights')  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        sizes: _coconut.typing.Sequence[float]  #231 (line in Coconut source)
        weights: _coconut.typing.Sequence[float]  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sizes, weights,) = _coconut.data_field_getters(2)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)

    def borders(self, room: float) -> _coconut.typing.Sequence[float]:  #234 (line in Coconut source)
        """Where each of them starts, and where the last one ends."""  #235 (line in Coconut source)
        total = sum(self.weights)  #236 (line in Coconut source)
        extra = (room - sum(self.sizes)) / total if total else 0  #237 (line in Coconut source)
        return tuple(scan((_coconut.operator.add), (size + extra * w for size, w in zip(self.sizes, self.weights)), 0))  #238 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sizes', 'weights'))  #238 (line in Coconut source)

def _tracks(amount: int, sized: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int, float, float])]) -> _Tracks:  #241 (line in Coconut source)
    """From each cell's place, span, size, and weight; what spans several isn't counted."""  #242 (line in Coconut source)
    alone = [(at, size, weight) for at, span, size, weight in sized if span == 1]  #243 (line in Coconut source)
    return _Tracks(  #244 (line in Coconut source)
        [max((size for at, size, _ in alone if at == i), default=0) for i in range(amount)],  #245 (line in Coconut source)
        [max((weight for at, _, weight in alone if at == i), default=0) for i in range(amount)])  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tracks)  #241 (line in Coconut source)


@do  #250 (line in Coconut source)
async def _sizes(grid: Grid[Renderable]) -> BackendProgram[(_coconut.typing.Tuple[_Tracks, _Tracks])]:  #251 (line in Coconut source)
    cells = tuple(_cells(0, 0, grid))  #252 (line in Coconut source)
    if TYPE_CHECKING:  #253 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(cell.value.minsize) for [_coconut_wildcard, _coconut_wildcard, cell] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #253 (line in Coconut source)
    else:  #253 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #253 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #253 (line in Coconut source)
            _coconut_match_check_8 = False  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_match_set_name_cell = _coconut_sentinel  #253 (line in Coconut source)
                cell = _coconut_sentinel  #253 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #253 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #253 (line in Coconut source)
            if _coconut_match_args_len == 1:  #253 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #253 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) == 3):  #253 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_68[2]  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_8 = True  #253 (line in Coconut source)
            if _coconut_match_check_8:  #253 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #253 (line in Coconut source)
            if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #253 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'sizes: RectSize[] = await traverse((def ((_, _, cell)) => cell.value.minsize), cells)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #253 (line in Coconut source)
            if _coconut_match_check_8 is False:  #253 (line in Coconut source)
                raise _coconut_FunctionMatchError('sizes: RectSize[] = await traverse((def ((_, _, cell)) => cell.value.minsize), cells)', _coconut_match_args, _coconut_match_kwargs)  #253 (line in Coconut source)
            return cell.value.minsize  #253 (line in Coconut source)

    sizes: _coconut.typing.Sequence[RectSize] = await traverse((((lambda _coconut_lambda_arg_0: ([(cell.value.minsize) for [_coconut_wildcard, _coconut_wildcard, cell] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), cells)  #253 (line in Coconut source)
    sized = [(x, y, cell.span, size, cell.weight) for (x, y, cell), size in zip(cells, sizes)]  #254 (line in Coconut source)
    return pure((  #255 (line in Coconut source)
        _tracks(width(grid), [(x, span[0], size[0], weight[0]) for x, _, span, size, weight in sized]),  #256 (line in Coconut source)
        _tracks(height(grid), [(y, span[1], size[1], weight[1]) for _, y, span, size, weight in sized])))  #257 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sizes)  #250 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #261 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def gridToRenderable(grid: Grid[Renderable[_coconut_typevar_A_15]]) -> Renderable[_coconut_typevar_A_15]:  #261 (line in Coconut source)
    """
    gridToRenderable :: Grid (Renderable a) -> Renderable a
    """  #264 (line in Coconut source)
    if TYPE_CHECKING:  #265 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((sum(columns.sizes), sum(rows.sizes))) for [columns, rows] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #266 (line in Coconut source)
    else:  #265 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #265 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)
            _coconut_match_check_9 = False  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_set_name_columns = _coconut_sentinel  #265 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut_sentinel  #265 (line in Coconut source)
                columns = _coconut_sentinel  #265 (line in Coconut source)
                rows = _coconut_sentinel  #265 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
            if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #265 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_69) == 2):  #265 (line in Coconut source)
                    _coconut_match_set_name_columns = _coconut_match_temp_69[0]  #265 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_69[1]  #265 (line in Coconut source)
                    if not _coconut_match_kwargs:  #265 (line in Coconut source)
                        _coconut_match_check_9 = True  #265 (line in Coconut source)
            if _coconut_match_check_9:  #265 (line in Coconut source)
                columns = _coconut_match_set_name_columns  #265 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #265 (line in Coconut source)
            if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #265 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_sizes(grid).__fmap__((def ((columns, rows)) => (sum(columns.sizes), sum(rows.sizes)))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #265 (line in Coconut source)
            if _coconut_match_check_9 is False:  #265 (line in Coconut source)
                raise _coconut_FunctionMatchError('_sizes(grid).__fmap__((def ((columns, rows)) => (sum(columns.sizes), sum(rows.sizes)))),', _coconut_match_args, _coconut_match_kwargs)  #265 (line in Coconut source)
            return (sum(columns.sizes), sum(rows.sizes))  #266 (line in Coconut source)

    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #265 (line in Coconut source)
        if TYPE_CHECKING:  #265 (line in Coconut source)
            size = _coconut.typing.cast(_coconut.typing.Any, None)  #265 (line in Coconut source)
        else:  #265 (line in Coconut source)
            try: size = _coconut_lambda_locals_0['size'] if 'size' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #265 (line in Coconut source)
            except _coconut.NameError: pass  #265 (line in Coconut source)
        if TYPE_CHECKING:  #265 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_draw(columns.borders(size[0]), rows.borders(size[1]), 0, 0, grid)) for [columns, rows] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #268 (line in Coconut source)
        else:  #265 (line in Coconut source)
            @_coconut_tco  #265 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #265 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)
                _coconut_match_check_10 = False  #265 (line in Coconut source)
                if TYPE_CHECKING:  #265 (line in Coconut source)
                    _coconut_match_set_name_columns = _coconut_sentinel  #265 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_sentinel  #265 (line in Coconut source)
                    columns = _coconut_sentinel  #265 (line in Coconut source)
                    rows = _coconut_sentinel  #265 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
                if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[0]  #265 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_70, _coconut.list) or _coconut.isinstance(_coconut_match_temp_70, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_70) == 2):  #265 (line in Coconut source)
                        _coconut_match_set_name_columns = _coconut_match_temp_70[0]  #265 (line in Coconut source)
                        _coconut_match_set_name_rows = _coconut_match_temp_70[1]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_10 = True  #265 (line in Coconut source)
                if _coconut_match_check_10:  #265 (line in Coconut source)
                    columns = _coconut_match_set_name_columns  #265 (line in Coconut source)
                    rows = _coconut_match_set_name_rows  #265 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_70, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_70, _coconut.str_like_types)):  #265 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((columns, rows)) => _draw(columns.borders(size[0]), rows.borders(size[1]), 0, 0, grid))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #265 (line in Coconut source)
                if _coconut_match_check_10 is False:  #265 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((columns, rows)) => _draw(columns.borders(size[0]), rows.borders(size[1]), 0, 0, grid))', _coconut_match_args, _coconut_match_kwargs)  #265 (line in Coconut source)
                return _coconut_tail_call_of(_draw)(columns.borders(size[0]), rows.borders(size[1]), 0, 0, grid)  #268 (line in Coconut source)

        return _coconut_lambda_2  #265 (line in Coconut source)
    return _coconut_tail_call_of(Renderable)(  #265 (line in Coconut source)
        _sizes(grid).__fmap__((((lambda _coconut_lambda_arg_0: ([((sum(columns.sizes), sum(rows.sizes))) for [columns, rows] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))),  #266 (line in Coconut source)
        lambda size: _sizes(grid).__bind__(  #267 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(_draw(columns.borders(size[0]), rows.borders(size[1]), 0, 0, grid)) for [columns, rows] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: size, )))))))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridToRenderable)  #261 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def _draw(xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float], i: int, j: int, grid: Grid[Renderable]) -> BackendProgram[PickFn[T.Any]]:  #273 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #273 (line in Coconut source)
else:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    @_coconut_match_params('5 xs, ys, i, j, grid', {"xs": '_coconut.typing.Sequence[float]', "ys": '_coconut.typing.Sequence[float]', "i": 'int', "j": 'int', "grid": 'Grid[Renderable]', "return": 'BackendProgram[PickFn[T.Any]]'})  #274 (line in Coconut source)
    def _draw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        if TYPE_CHECKING:  #273 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #273 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        if not _coconut_match_check_11:  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_across = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_sentinel  #275 (line in Coconut source)
                xs = _coconut_sentinel  #275 (line in Coconut source)
                ys = _coconut_sentinel  #275 (line in Coconut source)
                i = _coconut_sentinel  #275 (line in Coconut source)
                j = _coconut_sentinel  #275 (line in Coconut source)
                r = _coconut_sentinel  #275 (line in Coconut source)
                across = _coconut_sentinel  #275 (line in Coconut source)
                down = _coconut_sentinel  #275 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("xs" not in _coconut_match_kwargs) and ("ys" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("j" not in _coconut_match_kwargs):  #275 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #275 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_args[1]  #275 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[2]  #275 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_args[3]  #275 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[4]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_71, Value):  #275 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Value and _coconut.len(_coconut_match_temp_71) == 3 else _coconut_match_data_fields(_coconut_match_temp_71, Value, 'Value', 3)  #275 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_72[0]  #275 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_temp_72[1]  #275 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_73) == 2):  #275 (line in Coconut source)
                            _coconut_match_set_name_across = _coconut_match_temp_73[0]  #275 (line in Coconut source)
                            _coconut_match_set_name_down = _coconut_match_temp_73[1]  #275 (line in Coconut source)
                            if not _coconut_match_kwargs:  #275 (line in Coconut source)
                                _coconut_match_check_11 = True  #275 (line in Coconut source)
            if _coconut_match_check_11:  #275 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #275 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #275 (line in Coconut source)
                i = _coconut_match_set_name_i  #275 (line in Coconut source)
                j = _coconut_match_set_name_j  #275 (line in Coconut source)
                r = _coconut_match_set_name_r  #275 (line in Coconut source)
                across = _coconut_match_set_name_across  #275 (line in Coconut source)
                down = _coconut_match_set_name_down  #275 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types)):  #275 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _draw:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #275 (line in Coconut source)

                return _coconut_tail_call_of(_draw_cell)(  #275 (line in Coconut source)
                    r, Point(xs[i], ys[j]), Point(xs[min(i + across, len(xs) - 1)], ys[min(j + down, len(ys) - 1)]))  #276 (line in Coconut source)

        if not _coconut_match_check_11:  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #278 (line in Coconut source)
                xs = _coconut_sentinel  #278 (line in Coconut source)
                ys = _coconut_sentinel  #278 (line in Coconut source)
                i = _coconut_sentinel  #278 (line in Coconut source)
                j = _coconut_sentinel  #278 (line in Coconut source)
                a = _coconut_sentinel  #278 (line in Coconut source)
                b = _coconut_sentinel  #278 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("xs" not in _coconut_match_kwargs) and ("ys" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("j" not in _coconut_match_kwargs):  #278 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_args[1]  #278 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[2]  #278 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_args[3]  #278 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[4]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, Above):  #278 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is Above and _coconut.len(_coconut_match_temp_74) == 3 else _coconut_match_data_fields(_coconut_match_temp_74, Above, 'Above', 3)  #278 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #278 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_75[0]  #278 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_75[1]  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_11 = True  #278 (line in Coconut source)
            if _coconut_match_check_11:  #278 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #278 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #278 (line in Coconut source)
                i = _coconut_match_set_name_i  #278 (line in Coconut source)
                j = _coconut_match_set_name_j  #278 (line in Coconut source)
                a = _coconut_match_set_name_a  #278 (line in Coconut source)
                b = _coconut_match_set_name_b  #278 (line in Coconut source)

                return _coconut_tail_call_of(_both)(  #278 (line in Coconut source)
                    lambda _, y: y < ys[j + height(a)], _draw(xs, ys, i, j, a), _draw(xs, ys, i, j + height(a), b))  #279 (line in Coconut source)

        if not _coconut_match_check_11:  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #281 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #281 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #281 (line in Coconut source)
                xs = _coconut_sentinel  #281 (line in Coconut source)
                ys = _coconut_sentinel  #281 (line in Coconut source)
                i = _coconut_sentinel  #281 (line in Coconut source)
                j = _coconut_sentinel  #281 (line in Coconut source)
                a = _coconut_sentinel  #281 (line in Coconut source)
                b = _coconut_sentinel  #281 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("xs" not in _coconut_match_kwargs) and ("ys" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("j" not in _coconut_match_kwargs):  #281 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #281 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_args[1]  #281 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[2]  #281 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_args[3]  #281 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[4]  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Beside):  #281 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is Beside and _coconut.len(_coconut_match_temp_76) == 3 else _coconut_match_data_fields(_coconut_match_temp_76, Beside, 'Beside', 3)  #281 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #281 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_77[0]  #281 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_77[1]  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_11 = True  #281 (line in Coconut source)
            if _coconut_match_check_11:  #281 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #281 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #281 (line in Coconut source)
                i = _coconut_match_set_name_i  #281 (line in Coconut source)
                j = _coconut_match_set_name_j  #281 (line in Coconut source)
                a = _coconut_match_set_name_a  #281 (line in Coconut source)
                b = _coconut_match_set_name_b  #281 (line in Coconut source)

                return _coconut_tail_call_of(_both)(  #281 (line in Coconut source)
                    lambda x, _: x < xs[i + width(a)], _draw(xs, ys, i, j, a), _draw(xs, ys, i + width(a), j, b))  #282 (line in Coconut source)

        if not _coconut_match_check_11:  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #284 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #284 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #284 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #284 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #284 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #284 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #284 (line in Coconut source)
                xs = _coconut_sentinel  #284 (line in Coconut source)
                ys = _coconut_sentinel  #284 (line in Coconut source)
                i = _coconut_sentinel  #284 (line in Coconut source)
                j = _coconut_sentinel  #284 (line in Coconut source)
                a = _coconut_sentinel  #284 (line in Coconut source)
                b = _coconut_sentinel  #284 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("xs" not in _coconut_match_kwargs) and ("ys" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("j" not in _coconut_match_kwargs):  #284 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #284 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_args[1]  #284 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[2]  #284 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_args[3]  #284 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[4]  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, Overlay):  #284 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is Overlay and _coconut.len(_coconut_match_temp_78) == 3 else _coconut_match_data_fields(_coconut_match_temp_78, Overlay, 'Overlay', 3)  #284 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #284 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_79[0]  #284 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_79[1]  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_11 = True  #284 (line in Coconut source)
            if _coconut_match_check_11:  #284 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #284 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #284 (line in Coconut source)
                i = _coconut_match_set_name_i  #284 (line in Coconut source)
                j = _coconut_match_set_name_j  #284 (line in Coconut source)
                a = _coconut_match_set_name_a  #284 (line in Coconut source)
                b = _coconut_match_set_name_b  #284 (line in Coconut source)

                return _coconut_tail_call_of(_draw(xs, ys, i, j, b).__bind__)(  #284 (line in Coconut source)
                    lambda under: _draw(xs, ys, i, j, a).__fmap__(lambda over: lambda p: over(p).__alt__(under(p))))  #285 (line in Coconut source)

        if not _coconut_match_check_11:  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #287 (line in Coconut source)
            if _coconut_match_args_len == 5:  #287 (line in Coconut source)
                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                    _coconut_match_check_11 = True  #287 (line in Coconut source)
            if _coconut_match_check_11:  #287 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nullPickFn)  #287 (line in Coconut source)



        if _coconut_match_check_11 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _draw:', _coconut_match_args, _coconut_match_kwargs)  #273 (line in Coconut source)




@_coconut_tco  #290 (line in Coconut source)
def _both(first: _coconut.typing.Callable[[float, float], bool], a: BackendProgram, b: BackendProgram) -> BackendProgram[PickFn[T.Any]]:  #290 (line in Coconut source)
    return _coconut_tail_call_of(a.__bind__)(lambda pick_a: b.__fmap__(lambda pick_b: lambda p: (pick_a if first(p.x, p.y) else pick_b)(p)))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #290 (line in Coconut source)


@do  #294 (line in Coconut source)
async def _draw_cell(r: Renderable, start: Point, end: Point) -> BackendProgram[PickFn[T.Any]]:  #295 (line in Coconut source)
    p = await alignFillPoint(start)  #296 (line in Coconut source)
    q = await alignFillPoint(end)  #297 (line in Coconut source)
    pick = await withTranslation(p, r.render((q.x - p.x, q.y - p.y)))  #298 (line in Coconut source)
    return pure(lambda at: pick(Point(at.x - p.x, at.y - p.y)))  #299 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_cell)  #294 (line in Coconut source)


__all__ = [  #302 (line in Coconut source)
    "Span",  #303 (line in Coconut source)
    "SpaceWeight",  #304 (line in Coconut source)
    "Grid",  #305 (line in Coconut source)
    "Value",  #306 (line in Coconut source)
    "Above",  #307 (line in Coconut source)
    "Beside",  #308 (line in Coconut source)
    "Overlay",  #309 (line in Coconut source)
    "Empty",  #310 (line in Coconut source)
    "Null",  #311 (line in Coconut source)
    "width",  #312 (line in Coconut source)
    "height",  #313 (line in Coconut source)
    "tval",  #314 (line in Coconut source)
    "tspan",  #315 (line in Coconut source)
    "empty",  #316 (line in Coconut source)
    "nullt",  #317 (line in Coconut source)
    "above",  #318 (line in Coconut source)
    "beside",  #319 (line in Coconut source)
    "overlay",  #320 (line in Coconut source)
    "aboveN",  #321 (line in Coconut source)
    "besideN",  #322 (line in Coconut source)
    "wideAbove",  #323 (line in Coconut source)
    "aboveWide",  #324 (line in Coconut source)
    "tallBeside",  #325 (line in Coconut source)
    "besideTall",  #326 (line in Coconut source)
    "fullOverlayUnder",  #327 (line in Coconut source)
    "fullOverlayOver",  #328 (line in Coconut source)
    "weights",  #329 (line in Coconut source)
    "gridToRenderable"]  #330 (line in Coconut source)

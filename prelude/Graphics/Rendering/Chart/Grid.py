#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7d276d28

# Compiled with Coconut version 3.4.0-post_dev142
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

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


if TYPE_CHECKING:  #29 (line in Coconut source)
    Span = _coconut.TypeAliasType("Span", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    Span = _coconut_type_alias('Span', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #29 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    SpaceWeight = _coconut.TypeAliasType("SpaceWeight", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    SpaceWeight = _coconut_type_alias('SpaceWeight', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #30 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #51 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_type_first_Grid(_coconut.type_first['Grid']): pass  # pyright: ignore[reportMissingTypeArgument]  #33 (line in Coconut source)
class _coconut_union_Grid(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    data Grid a
        = Value (a, Span, SpaceWeight)
        | Above (Grid a) (Grid a) Size
        | Beside (Grid a) (Grid a) Size
        | Overlay (Grid a) (Grid a) Size
        | Empty
        | Null
    """  #42 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Grid[_coconut.typing.Any]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Grid[_coconut.typing.Any]]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('Value', 'Above', 'Beside', 'Overlay', 'Empty', 'Null')  #33 (line in Coconut source)

    if TYPE_CHECKING:  #51 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Value[_coconut_typevar_A_0], Above[_coconut_typevar_A_0], Beside[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0], Null[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Grid[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #51 (line in Coconut source)
                if _coconut.isinstance(self, Value) or _coconut.isinstance(self, Above) or _coconut.isinstance(self, Beside) or _coconut.isinstance(self, Overlay) or _coconut.isinstance(self, Empty) or _coconut.isinstance(self, Null):  #51 (line in Coconut source)
                    pass  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #51 (line in Coconut source)
            if _coconut.isinstance(self, Value):  #53 (line in Coconut source)
                x = self.value  #53 (line in Coconut source)
                span = self.span  #53 (line in Coconut source)
                weight = self.weight  #53 (line in Coconut source)
                return Value(func(x), span, weight)  #53 (line in Coconut source)
            if _coconut.isinstance(self, Above):  #54 (line in Coconut source)
                _coconut_case_a_0 = self.top  #54 (line in Coconut source)
                _coconut_case_b_0 = self.bottom  #54 (line in Coconut source)
                _coconut_case_size_0 = self.size  #54 (line in Coconut source)
                return Above(  #54 (line in Coconut source)
                    _coconut_case_a_0.__fmap__(func), _coconut_case_b_0.__fmap__(func), _coconut_case_size_0)  #55 (line in Coconut source)
            if _coconut.isinstance(self, Beside):  #57 (line in Coconut source)
                _coconut_case_a_1 = self.left  #57 (line in Coconut source)
                _coconut_case_b_1 = self.right  #57 (line in Coconut source)
                _coconut_case_size_1 = self.size  #57 (line in Coconut source)
                return Beside(  #57 (line in Coconut source)
                    _coconut_case_a_1.__fmap__(func), _coconut_case_b_1.__fmap__(func), _coconut_case_size_1)  #58 (line in Coconut source)
            if _coconut.isinstance(self, Overlay):  #60 (line in Coconut source)
                _coconut_case_a_2 = self.over  #60 (line in Coconut source)
                _coconut_case_b_2 = self.under  #60 (line in Coconut source)
                _coconut_case_size_2 = self.size  #60 (line in Coconut source)
                return Overlay(  #60 (line in Coconut source)
                    _coconut_case_a_2.__fmap__(func), _coconut_case_b_2.__fmap__(func), _coconut_case_size_2)  #61 (line in Coconut source)
            if _coconut.isinstance(self, Empty):  #63 (line in Coconut source)
                return Empty()  #63 (line in Coconut source)
            if _coconut.isinstance(self, Null):  #64 (line in Coconut source)
                return Null()  #64 (line in Coconut source)

            raise _coconut.NotImplementedError  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #51 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
            if not _coconut_match_check_0:  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Value):  #53 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Value and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Value, 'Value', 3)  #53 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #53 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #53 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #53 (line in Coconut source)
                            _coconut_match_set_name_span = _coconut_match_temp_2[1]  #53 (line in Coconut source)
                            _coconut_match_set_name_weight = _coconut_match_temp_2[2]  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    x = _coconut_match_set_name_x  #53 (line in Coconut source)
                    span = _coconut_match_set_name_span  #53 (line in Coconut source)
                    weight = _coconut_match_set_name_weight  #53 (line in Coconut source)
                    func = _coconut_match_set_name_func  #53 (line in Coconut source)

                    return Value(func(x), span, weight)  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Above):  #54 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Above and _coconut.len(_coconut_match_temp_3) == 3 else _coconut_match_data_fields(_coconut_match_temp_3, Above, 'Above', 3)  #54 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #54 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #54 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_5[0]  #54 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_5[1]  #54 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_5[2]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    a = _coconut_match_set_name_a  #54 (line in Coconut source)
                    b = _coconut_match_set_name_b  #54 (line in Coconut source)
                    size = _coconut_match_set_name_size  #54 (line in Coconut source)
                    func = _coconut_match_set_name_func  #54 (line in Coconut source)

                    return Above(  #54 (line in Coconut source)
                        a.__fmap__(func), b.__fmap__(func), size)  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Beside):  #57 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Beside and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, Beside, 'Beside', 3)  #57 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7  #57 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #57 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_8[0]  #57 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_8[1]  #57 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_8[2]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    a = _coconut_match_set_name_a  #57 (line in Coconut source)
                    b = _coconut_match_set_name_b  #57 (line in Coconut source)
                    size = _coconut_match_set_name_size  #57 (line in Coconut source)
                    func = _coconut_match_set_name_func  #57 (line in Coconut source)

                    return Beside(  #57 (line in Coconut source)
                        a.__fmap__(func), b.__fmap__(func), size)  #58 (line in Coconut source)

            if not _coconut_match_check_0:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #60 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #60 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Overlay):  #60 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Overlay and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, Overlay, 'Overlay', 3)  #60 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_10  #60 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #60 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_11[0]  #60 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_11[1]  #60 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_11[2]  #60 (line in Coconut source)
                            if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    a = _coconut_match_set_name_a  #60 (line in Coconut source)
                    b = _coconut_match_set_name_b  #60 (line in Coconut source)
                    size = _coconut_match_set_name_size  #60 (line in Coconut source)
                    func = _coconut_match_set_name_func  #60 (line in Coconut source)

                    return Overlay(  #60 (line in Coconut source)
                        a.__fmap__(func), b.__fmap__(func), size)  #61 (line in Coconut source)

            if not _coconut_match_check_0:  #63 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
                if _coconut_match_args_len == 2:  #63 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Empty):  #63 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Empty and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Empty, 'Empty', 0)  #63 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_0 = True  #63 (line in Coconut source)
                if _coconut_match_check_0:  #63 (line in Coconut source)

                    return Empty()  #63 (line in Coconut source)

            if not _coconut_match_check_0:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
                if _coconut_match_args_len == 2:  #64 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Null):  #64 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Null and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, Null, 'Null', 0)  #64 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)

                    return Null()  #64 (line in Coconut source)


            if _coconut_match_check_0 is False:  #51 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




    if TYPE_CHECKING:  #66 (line in Coconut source)
        @_coconut_tco  #66 (line in Coconut source)
        def __toRenderable__(self: _coconut.typing.Union[Value[_coconut_typevar_A_0], Above[_coconut_typevar_A_0], Beside[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0], Null[_coconut_typevar_A_0]]) -> Renderable[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)

            grid = self  #68 (line in Coconut source)
            return gridToRenderable(grid.__fmap__(toRenderable))  #68 (line in Coconut source)


    else:  #66 (line in Coconut source)
        @_coconut_tco  #66 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Renderable[T.Any]'}, classdict=_coconut.locals())  #66 (line in Coconut source)
        def __toRenderable__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #66 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #66 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #66 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
            if not _coconut_match_check_1:  #68 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("grid" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("grid")  #68 (line in Coconut source)
                    _coconut_match_set_name_grid = _coconut_match_temp_16  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_1 = True  #68 (line in Coconut source)
                if _coconut_match_check_1:  #68 (line in Coconut source)
                    grid = _coconut_match_set_name_grid  #68 (line in Coconut source)

                    return _coconut_tail_call_of(gridToRenderable)(grid.__fmap__(toRenderable))  #68 (line in Coconut source)



            if _coconut_match_check_1 is False:  #66 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toRenderable__', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Grid = _coconut.class_named(_coconut_py_str('Grid'))(_coconut_union_Grid)  #33 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_tuple_Value(_coconut.typing.Tuple['_coconut_typevar_A_0', 'Span', 'SpaceWeight'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        pass  #43 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut_type_first_Grid, _coconut_data_tuple_Value[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __match_args__ = ('value', 'span', 'weight')  #43 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0', span: 'Span', weight: 'SpaceWeight'):  #43 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def span(self) -> 'Span':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def weight(self) -> 'SpaceWeight':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut.NamedTuple("Value", [("value", '_coconut_typevar_A_0'), ("span", 'Span'), ("weight", 'SpaceWeight')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class Value(_coconut_union_Grid[_coconut_typevar_A_0], _coconut_data_fields_Value[_coconut_typevar_A_0], _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('value', 'span', 'weight')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        value: _coconut_typevar_A_0  #43 (line in Coconut source)
        span: Span  #43 (line in Coconut source)
        weight: SpaceWeight  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, span, weight,) = _coconut.data_field_getters(3)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'span', 'weight'))  #43 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_tuple_Above(_coconut.typing.Tuple['Grid[_coconut_typevar_A_0]', 'Grid[_coconut_typevar_A_0]', '(_coconut.typing.Tuple[int, int])'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #44 (line in Coconut source)
        pass  #44 (line in Coconut source)
    class _coconut_data_fields_Above(_coconut_type_first_Grid, _coconut_data_tuple_Above[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #44 (line in Coconut source)
        __match_args__ = ('top', 'bottom', 'size')  #44 (line in Coconut source)
        def __new__(cls, top: 'Grid[_coconut_typevar_A_0]', bottom: 'Grid[_coconut_typevar_A_0]', size: '(_coconut.typing.Tuple[int, int])'):  #44 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def top(self) -> 'Grid[_coconut_typevar_A_0]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def bottom(self) -> 'Grid[_coconut_typevar_A_0]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def size(self) -> '(_coconut.typing.Tuple[int, int])':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields_Above(_coconut.NamedTuple("Above", [("top", 'Grid[_coconut_typevar_A_0]'), ("bottom", 'Grid[_coconut_typevar_A_0]'), ("size", '(_coconut.typing.Tuple[int, int])')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
class Above(_coconut_union_Grid[_coconut_typevar_A_0], _coconut_data_fields_Above[_coconut_typevar_A_0], _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('top', 'bottom', 'size')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        top: Grid[_coconut_typevar_A_0]  #44 (line in Coconut source)
        bottom: Grid[_coconut_typevar_A_0]  #44 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int])  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (top, bottom, size,) = _coconut.data_field_getters(3)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('top', 'bottom', 'size'))  #44 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_tuple_Beside(_coconut.typing.Tuple['Grid[_coconut_typevar_A_0]', 'Grid[_coconut_typevar_A_0]', '(_coconut.typing.Tuple[int, int])'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
        pass  #45 (line in Coconut source)
    class _coconut_data_fields_Beside(_coconut_type_first_Grid, _coconut_data_tuple_Beside[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
        __match_args__ = ('left', 'right', 'size')  #45 (line in Coconut source)
        def __new__(cls, left: 'Grid[_coconut_typevar_A_0]', right: 'Grid[_coconut_typevar_A_0]', size: '(_coconut.typing.Tuple[int, int])'):  #45 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def left(self) -> 'Grid[_coconut_typevar_A_0]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def right(self) -> 'Grid[_coconut_typevar_A_0]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def size(self) -> '(_coconut.typing.Tuple[int, int])':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_Beside(_coconut.NamedTuple("Beside", [("left", 'Grid[_coconut_typevar_A_0]'), ("right", 'Grid[_coconut_typevar_A_0]'), ("size", '(_coconut.typing.Tuple[int, int])')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class Beside(_coconut_union_Grid[_coconut_typevar_A_0], _coconut_data_fields_Beside[_coconut_typevar_A_0], _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('left', 'right', 'size')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        left: Grid[_coconut_typevar_A_0]  #45 (line in Coconut source)
        right: Grid[_coconut_typevar_A_0]  #45 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int])  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right, size,) = _coconut.data_field_getters(3)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right', 'size'))  #45 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    class _coconut_data_tuple_Overlay(_coconut.typing.Tuple['Grid[_coconut_typevar_A_0]', 'Grid[_coconut_typevar_A_0]', '(_coconut.typing.Tuple[int, int])'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
        pass  #46 (line in Coconut source)
    class _coconut_data_fields_Overlay(_coconut_type_first_Grid, _coconut_data_tuple_Overlay[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
        __match_args__ = ('over', 'under', 'size')  #46 (line in Coconut source)
        def __new__(cls, over: 'Grid[_coconut_typevar_A_0]', under: 'Grid[_coconut_typevar_A_0]', size: '(_coconut.typing.Tuple[int, int])'):  #46 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def over(self) -> 'Grid[_coconut_typevar_A_0]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def under(self) -> 'Grid[_coconut_typevar_A_0]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def size(self) -> '(_coconut.typing.Tuple[int, int])':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    class _coconut_data_fields_Overlay(_coconut.NamedTuple("Overlay", [("over", 'Grid[_coconut_typevar_A_0]'), ("under", 'Grid[_coconut_typevar_A_0]'), ("size", '(_coconut.typing.Tuple[int, int])')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
        __slots__ = ()  #46 (line in Coconut source)
class Overlay(_coconut_union_Grid[_coconut_typevar_A_0], _coconut_data_fields_Overlay[_coconut_typevar_A_0], _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('over', 'under', 'size')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        over: Grid[_coconut_typevar_A_0]  #46 (line in Coconut source)
        under: Grid[_coconut_typevar_A_0]  #46 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int])  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (over, under, size,) = _coconut.data_field_getters(3)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('over', 'under', 'size'))  #46 (line in Coconut source)
class Empty(_coconut_union_Grid[_coconut_typevar_A_0], _coconut.collections.namedtuple("Empty", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class Null(_coconut_union_Grid[_coconut_typevar_A_0], _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    _coconut_never_type_Grid: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Value[_coconut.typing.Any], _coconut_data_tuple_Above[_coconut.typing.Any], _coconut_data_tuple_Beside[_coconut.typing.Any], _coconut_data_tuple_Overlay[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #33 (line in Coconut source)
    Grid: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Grid, Value[_coconut_typevar_A_0], Above[_coconut_typevar_A_0], Beside[_coconut_typevar_A_0], Overlay[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0], Null[_coconut_typevar_A_0]]  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_Grid.__union_variants__ = (Value, Above, Beside, Overlay, Empty, Null)  #33 (line in Coconut source)
    _coconut_union_Grid.__union__ = _coconut_union_Grid  #33 (line in Coconut source)
    Grid = _coconut_union_Grid  #33 (line in Coconut source)

if TYPE_CHECKING:  #71 (line in Coconut source)
    def _size_of(grid: Grid) -> (_coconut.typing.Tuple[int, int]):  #71 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #71 (line in Coconut source)
            if _coconut.isinstance(grid, Null) or _coconut.isinstance(grid, Empty) or _coconut.isinstance(grid, Value) or _coconut.isinstance(grid, Above) or _coconut.isinstance(grid, Beside) or _coconut.isinstance(grid, Overlay):  #71 (line in Coconut source)
                pass  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                _coconut.match_must_be_total(grid)  #71 (line in Coconut source)
        if _coconut.isinstance(grid, Null):  #73 (line in Coconut source)
            return (0, 0)  #73 (line in Coconut source)
        if _coconut.isinstance(grid, Empty):  #74 (line in Coconut source)
            return (1, 1)  #74 (line in Coconut source)
        if _coconut.isinstance(grid, Value):  #75 (line in Coconut source)
            return (1, 1)  #75 (line in Coconut source)
        if (_coconut.isinstance(grid, Above) or _coconut.isinstance(grid, Beside) or _coconut.isinstance(grid, Overlay)):  #76 (line in Coconut source)
            size = _coconut_sentinel  #76 (line in Coconut source)
            return size  #76 (line in Coconut source)


        raise _coconut.NotImplementedError  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_match_params('1 grid', {"grid": 'Grid', "return": '(_coconut.typing.Tuple[int, int])'})  #71 (line in Coconut source)
    def _size_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        if not _coconut_match_check_2:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Null):  #73 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Null and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, Null, 'Null', 0)  #73 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_2 = True  #73 (line in Coconut source)
            if _coconut_match_check_2:  #73 (line in Coconut source)

                return (0, 0)  #73 (line in Coconut source)

        if not _coconut_match_check_2:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Empty):  #74 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Empty and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, Empty, 'Empty', 0)  #74 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_2 = True  #74 (line in Coconut source)
            if _coconut_match_check_2:  #74 (line in Coconut source)

                return (1, 1)  #74 (line in Coconut source)

        if not _coconut_match_check_2:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Value):  #75 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Value and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, Value, 'Value', 3)  #75 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_2 = True  #75 (line in Coconut source)
            if _coconut_match_check_2:  #75 (line in Coconut source)

                return (1, 1)  #75 (line in Coconut source)

        if not _coconut_match_check_2:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_2 = True  #76 (line in Coconut source)
            if _coconut_match_check_2:  #76 (line in Coconut source)
                _coconut_match_check_2 = False  #76 (line in Coconut source)
                if not _coconut_match_check_2:  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, Above):  #76 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Above and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, Above, 'Above', 3)  #76 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_24[2]  #76 (line in Coconut source)
                            _coconut_match_check_2 = True  #76 (line in Coconut source)
                    if _coconut_match_check_2:  #76 (line in Coconut source)
                        size = _coconut_match_set_name_size  #76 (line in Coconut source)

                if not _coconut_match_check_2:  #76 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_23  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Beside):  #76 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Beside and _coconut.len(_coconut_match_temp_25) == 3 else _coconut_match_data_fields(_coconut_match_temp_25, Beside, 'Beside', 3)  #76 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_26[2]  #76 (line in Coconut source)
                            _coconut_match_check_2 = True  #76 (line in Coconut source)
                    if _coconut_match_check_2:  #76 (line in Coconut source)
                        size = _coconut_match_set_name_size  #76 (line in Coconut source)

                if not _coconut_match_check_2:  #76 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_23  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Overlay):  #76 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Overlay and _coconut.len(_coconut_match_temp_27) == 3 else _coconut_match_data_fields(_coconut_match_temp_27, Overlay, 'Overlay', 3)  #76 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_28[2]  #76 (line in Coconut source)
                            _coconut_match_check_2 = True  #76 (line in Coconut source)
                    if _coconut_match_check_2:  #76 (line in Coconut source)
                        size = _coconut_match_set_name_size  #76 (line in Coconut source)

            if _coconut_match_check_2:  #76 (line in Coconut source)

                return size  #76 (line in Coconut source)



        if _coconut_match_check_2 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _size_of', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




def width(grid: Grid) -> int:  #79 (line in Coconut source)
    """
    width :: Grid a -> Int
    -- its number of columns
    """  #83 (line in Coconut source)
    return _size_of(grid)[0]  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(width)  #79 (line in Coconut source)


def height(grid: Grid) -> int:  #87 (line in Coconut source)
    """
    height :: Grid a -> Int
    """  #90 (line in Coconut source)
    return _size_of(grid)[1]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(height)  #87 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #94 (line in Coconut source)

def tval(x: _coconut_typevar_A_1) -> Grid[_coconut_typevar_A_1]:  #94 (line in Coconut source)
    """
    tval :: a -> Grid a
    -- one cell, which only gets as much room as it needs (see weights)
    """  #98 (line in Coconut source)
    return Value(x, (1, 1), (0, 0))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tval)  #94 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #102 (line in Coconut source)

def tspan(x: _coconut_typevar_A_2, span: Span) -> Grid[_coconut_typevar_A_2]:  #102 (line in Coconut source)
    """
    tspan :: a -> Span -> Grid a
    -- one cell that goes on over others
    """  #106 (line in Coconut source)
    return Value(x, span, (1, 1))  #107 (line in Coconut source)


#: empty :: Grid a
#: -- one cell, with nothing in it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(tspan)  #102 (line in Coconut source)


empty: Grid[T.Any] = Empty()  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)

#: nullt :: Grid a
#: -- without any cells
nullt: Grid[T.Any] = Null()  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #119 (line in Coconut source)
    def above(a: Grid[_coconut_typevar_A_3], b: Grid[_coconut_typevar_A_3]) -> Grid[_coconut_typevar_A_3]:  #119 (line in Coconut source)
        """
    above :: Grid a -> Grid a -> Grid a
    (./.) = above
    """  #119 (line in Coconut source)

        if _coconut.isinstance(a, Null):  #125 (line in Coconut source)
            return b  #125 (line in Coconut source)
        if _coconut.isinstance(b, Null):  #126 (line in Coconut source)
            return a  #126 (line in Coconut source)
        return Above(a, b, (max(width(a), width(b)), height(a) + height(b)))  #127 (line in Coconut source)


else:  #119 (line in Coconut source)
    @_coconut_match_params('0 a, b')  #119 (line in Coconut source)
    def above(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    above :: Grid a -> Grid a -> Grid a
    (./.) = above
    """  #119 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #119 (line in Coconut source)
        if not _coconut_match_check_3:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Null):  #125 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Null and _coconut.len(_coconut_match_temp_29) == 0 else _coconut_match_data_fields(_coconut_match_temp_29, Null, 'Null', 0)  #125 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_30  #125 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_3 = True  #125 (line in Coconut source)
            if _coconut_match_check_3:  #125 (line in Coconut source)
                b = _coconut_match_set_name_b  #125 (line in Coconut source)

                return b  #125 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Null):  #126 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Null and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, Null, 'Null', 0)  #126 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                a = _coconut_match_set_name_a  #126 (line in Coconut source)

                return a  #126 (line in Coconut source)

        if not _coconut_match_check_3:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #127 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #127 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_34  #127 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_35  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_3 = True  #127 (line in Coconut source)
            if _coconut_match_check_3:  #127 (line in Coconut source)
                a = _coconut_match_set_name_a  #127 (line in Coconut source)
                b = _coconut_match_set_name_b  #127 (line in Coconut source)

                return Above(a, b, (max(width(a), width(b)), height(a) + height(b)))  #127 (line in Coconut source)



        if _coconut_match_check_3 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def above[A]', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




if TYPE_CHECKING:  #130 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #130 (line in Coconut source)
    def beside(a: Grid[_coconut_typevar_A_4], b: Grid[_coconut_typevar_A_4]) -> Grid[_coconut_typevar_A_4]:  #130 (line in Coconut source)
        """
    beside :: Grid a -> Grid a -> Grid a
    (.|.) = beside
    """  #130 (line in Coconut source)

        if _coconut.isinstance(a, Null):  #136 (line in Coconut source)
            return b  #136 (line in Coconut source)
        if _coconut.isinstance(b, Null):  #137 (line in Coconut source)
            return a  #137 (line in Coconut source)
        return Beside(a, b, (width(a) + width(b), max(height(a), height(b))))  #138 (line in Coconut source)


else:  #130 (line in Coconut source)
    @_coconut_match_params('0 a, b')  #130 (line in Coconut source)
    def beside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """
    beside :: Grid a -> Grid a -> Grid a
    (.|.) = beside
    """  #130 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #130 (line in Coconut source)
        if not _coconut_match_check_4:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #136 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Null):  #136 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is Null and _coconut.len(_coconut_match_temp_36) == 0 else _coconut_match_data_fields(_coconut_match_temp_36, Null, 'Null', 0)  #136 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_37  #136 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_4 = True  #136 (line in Coconut source)
            if _coconut_match_check_4:  #136 (line in Coconut source)
                b = _coconut_match_set_name_b  #136 (line in Coconut source)

                return b  #136 (line in Coconut source)

        if not _coconut_match_check_4:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Null):  #137 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Null and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, Null, 'Null', 0)  #137 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_4 = True  #137 (line in Coconut source)
            if _coconut_match_check_4:  #137 (line in Coconut source)
                a = _coconut_match_set_name_a  #137 (line in Coconut source)

                return a  #137 (line in Coconut source)

        if not _coconut_match_check_4:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #138 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #138 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_41  #138 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_42  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_4 = True  #138 (line in Coconut source)
            if _coconut_match_check_4:  #138 (line in Coconut source)
                a = _coconut_match_set_name_a  #138 (line in Coconut source)
                b = _coconut_match_set_name_b  #138 (line in Coconut source)

                return Beside(a, b, (width(a) + width(b), max(height(a), height(b))))  #138 (line in Coconut source)



        if _coconut_match_check_4 is False:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def beside[A]', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)




if TYPE_CHECKING:  #141 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #141 (line in Coconut source)
    def overlay(a: Grid[_coconut_typevar_A_5], b: Grid[_coconut_typevar_A_5]) -> Grid[_coconut_typevar_A_5]:  #141 (line in Coconut source)
        """
    overlay :: Grid a -> Grid a -> Grid a
    -- the first is on top
    """  #141 (line in Coconut source)

        if _coconut.isinstance(a, Null):  #147 (line in Coconut source)
            return b  #147 (line in Coconut source)
        if _coconut.isinstance(b, Null):  #148 (line in Coconut source)
            return a  #148 (line in Coconut source)
        return Overlay(a, b, (max(width(a), width(b)), max(height(a), height(b))))  #149 (line in Coconut source)


else:  #141 (line in Coconut source)
    @_coconut_match_params('0 a, b')  #141 (line in Coconut source)
    def overlay(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
        """
    overlay :: Grid a -> Grid a -> Grid a
    -- the first is on top
    """  #141 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
        if not _coconut_match_check_5:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #147 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Null):  #147 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Null and _coconut.len(_coconut_match_temp_43) == 0 else _coconut_match_data_fields(_coconut_match_temp_43, Null, 'Null', 0)  #147 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_44  #147 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_5 = True  #147 (line in Coconut source)
            if _coconut_match_check_5:  #147 (line in Coconut source)
                b = _coconut_match_set_name_b  #147 (line in Coconut source)

                return b  #147 (line in Coconut source)

        if not _coconut_match_check_5:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Null):  #148 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Null and _coconut.len(_coconut_match_temp_46) == 0 else _coconut_match_data_fields(_coconut_match_temp_46, Null, 'Null', 0)  #148 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_5 = True  #148 (line in Coconut source)
            if _coconut_match_check_5:  #148 (line in Coconut source)
                a = _coconut_match_set_name_a  #148 (line in Coconut source)

                return a  #148 (line in Coconut source)

        if not _coconut_match_check_5:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #149 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #149 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_48  #149 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_49  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_5 = True  #149 (line in Coconut source)
            if _coconut_match_check_5:  #149 (line in Coconut source)
                a = _coconut_match_set_name_a  #149 (line in Coconut source)
                b = _coconut_match_set_name_b  #149 (line in Coconut source)

                return Overlay(a, b, (max(width(a), width(b)), max(height(a), height(b))))  #149 (line in Coconut source)



        if _coconut_match_check_5 is False:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def overlay[A]', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)




@_coconut_tco  #152 (line in Coconut source)
def _coconut_op_U2e_U7c_U2e(a: Grid, b: Grid) -> Grid:  #152 (line in Coconut source)
    return _coconut_tail_call_of(beside)(a, b)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U2e)  #152 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _coconut_op_U2e_U2f_U2e(a: Grid, b: Grid) -> Grid:  #155 (line in Coconut source)
    return _coconut_tail_call_of(above)(a, b)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U2f_U2e)  #155 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #158 (line in Coconut source)

def aboveN(grids: _coconut.typing.Iterable[Grid[_coconut_typevar_A_6]]) -> Grid[_coconut_typevar_A_6]:  #158 (line in Coconut source)
    """
    aboveN :: [Grid a] -> Grid a
    """  #161 (line in Coconut source)
    return reduce(above, grids, nullt)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aboveN)  #158 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #165 (line in Coconut source)

def besideN(grids: _coconut.typing.Iterable[Grid[_coconut_typevar_A_7]]) -> Grid[_coconut_typevar_A_7]:  #165 (line in Coconut source)
    """
    besideN :: [Grid a] -> Grid a
    """  #168 (line in Coconut source)
    return reduce(beside, grids, nullt)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(besideN)  #165 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def wideAbove(x: _coconut_typevar_A_8, grid: Grid[_coconut_typevar_A_8]) -> Grid[_coconut_typevar_A_8]:  #172 (line in Coconut source)
    """
    wideAbove :: a -> Grid a -> Grid a
    -- with something above all of its columns
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(above)(Value(x, (width(grid), 1), (0, 0)), grid)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wideAbove)  #172 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def aboveWide(grid: Grid[_coconut_typevar_A_9], x: _coconut_typevar_A_9) -> Grid[_coconut_typevar_A_9]:  #180 (line in Coconut source)
    """
    aboveWide :: Grid a -> a -> Grid a
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(above)(grid, Value(x, (width(grid), 1), (0, 0)))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aboveWide)  #180 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def tallBeside(x: _coconut_typevar_A_10, grid: Grid[_coconut_typevar_A_10]) -> Grid[_coconut_typevar_A_10]:  #187 (line in Coconut source)
    """
    tallBeside :: a -> Grid a -> Grid a
    -- with something to the left of all of its rows
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(beside)(Value(x, (1, height(grid)), (0, 0)), grid)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tallBeside)  #187 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def besideTall(grid: Grid[_coconut_typevar_A_11], x: _coconut_typevar_A_11) -> Grid[_coconut_typevar_A_11]:  #195 (line in Coconut source)
    """
    besideTall :: Grid a -> a -> Grid a
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(beside)(grid, Value(x, (1, height(grid)), (0, 0)))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(besideTall)  #195 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def fullOverlayUnder(x: _coconut_typevar_A_12, grid: Grid[_coconut_typevar_A_12]) -> Grid[_coconut_typevar_A_12]:  #202 (line in Coconut source)
    """
    fullOverlayUnder :: a -> Grid a -> Grid a
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(grid, tspan(x, _size_of(grid)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullOverlayUnder)  #202 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def fullOverlayOver(x: _coconut_typevar_A_13, grid: Grid[_coconut_typevar_A_13]) -> Grid[_coconut_typevar_A_13]:  #209 (line in Coconut source)
    """
    fullOverlayOver :: a -> Grid a -> Grid a
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(overlay)(tspan(x, _size_of(grid)), grid)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullOverlayOver)  #209 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    _coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #216 (line in Coconut source)
    def weights(weight: SpaceWeight, grid: Grid[_coconut_typevar_A_14]) -> Grid[_coconut_typevar_A_14]:  #216 (line in Coconut source)
        """
    weights :: SpaceWeight -> Grid a -> Grid a
    -- how much of the width and height that's left each cell gets
    """  #216 (line in Coconut source)

        if _coconut.isinstance(grid, Value):  #222 (line in Coconut source)
            x = grid.value  #222 (line in Coconut source)
            span = grid.span  #222 (line in Coconut source)
            return Value(x, span, weight)  #222 (line in Coconut source)
        if _coconut.isinstance(grid, Above):  #223 (line in Coconut source)
            _coconut_case_a_3 = grid.top  #223 (line in Coconut source)
            _coconut_case_b_3 = grid.bottom  #223 (line in Coconut source)
            _coconut_case_size_3 = grid.size  #223 (line in Coconut source)
            return Above(weights(weight, _coconut_case_a_3), weights(weight, _coconut_case_b_3), _coconut_case_size_3)  #223 (line in Coconut source)
        if _coconut.isinstance(grid, Beside):  #224 (line in Coconut source)
            _coconut_case_a_4 = grid.left  #224 (line in Coconut source)
            _coconut_case_b_4 = grid.right  #224 (line in Coconut source)
            _coconut_case_size_4 = grid.size  #224 (line in Coconut source)
            return Beside(  #224 (line in Coconut source)
                weights(weight, _coconut_case_a_4), weights(weight, _coconut_case_b_4), _coconut_case_size_4)  #225 (line in Coconut source)
        if _coconut.isinstance(grid, Overlay):  #227 (line in Coconut source)
            _coconut_case_a_5 = grid.over  #227 (line in Coconut source)
            _coconut_case_b_5 = grid.under  #227 (line in Coconut source)
            _coconut_case_size_5 = grid.size  #227 (line in Coconut source)
            return Overlay(  #227 (line in Coconut source)
                weights(weight, _coconut_case_a_5), weights(weight, _coconut_case_b_5), _coconut_case_size_5)  #228 (line in Coconut source)
        return grid  #230 (line in Coconut source)


# Drawing:


else:  #216 (line in Coconut source)
    @_coconut_match_params('0 weight, grid', {"weight": 'SpaceWeight'})  #216 (line in Coconut source)
    def weights(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)
        """
    weights :: SpaceWeight -> Grid a -> Grid a
    -- how much of the width and height that's left each cell gets
    """  #216 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        if not _coconut_match_check_6:  #222 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("weight" not in _coconut_match_kwargs):  #222 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_match_args[0]  #222 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Value):  #222 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Value and _coconut.len(_coconut_match_temp_50) == 3 else _coconut_match_data_fields(_coconut_match_temp_50, Value, 'Value', 3)  #222 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #222 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_51[0]  #222 (line in Coconut source)
                        _coconut_match_set_name_span = _coconut_match_temp_51[1]  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_6 = True  #222 (line in Coconut source)
            if _coconut_match_check_6:  #222 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #222 (line in Coconut source)
                x = _coconut_match_set_name_x  #222 (line in Coconut source)
                span = _coconut_match_set_name_span  #222 (line in Coconut source)

                return Value(x, span, weight)  #222 (line in Coconut source)

        if not _coconut_match_check_6:  #223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("weight" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_match_args[0]  #223 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Above):  #223 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is Above and _coconut.len(_coconut_match_temp_52) == 3 else _coconut_match_data_fields(_coconut_match_temp_52, Above, 'Above', 3)  #223 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #223 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_53[0]  #223 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_53[1]  #223 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_53[2]  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_6 = True  #223 (line in Coconut source)
            if _coconut_match_check_6:  #223 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #223 (line in Coconut source)
                a = _coconut_match_set_name_a  #223 (line in Coconut source)
                b = _coconut_match_set_name_b  #223 (line in Coconut source)
                size = _coconut_match_set_name_size  #223 (line in Coconut source)

                return Above(weights(weight, a), weights(weight, b), size)  #223 (line in Coconut source)

        if not _coconut_match_check_6:  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("weight" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Beside):  #224 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54 if _coconut_type(_coconut_match_temp_54) is Beside and _coconut.len(_coconut_match_temp_54) == 3 else _coconut_match_data_fields(_coconut_match_temp_54, Beside, 'Beside', 3)  #224 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_55[0]  #224 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_55[1]  #224 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_55[2]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_6 = True  #224 (line in Coconut source)
            if _coconut_match_check_6:  #224 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #224 (line in Coconut source)
                a = _coconut_match_set_name_a  #224 (line in Coconut source)
                b = _coconut_match_set_name_b  #224 (line in Coconut source)
                size = _coconut_match_set_name_size  #224 (line in Coconut source)

                return Beside(  #224 (line in Coconut source)
                    weights(weight, a), weights(weight, b), size)  #225 (line in Coconut source)

        if not _coconut_match_check_6:  #227 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("weight" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                _coconut_match_set_name_weight = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Overlay):  #227 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is Overlay and _coconut.len(_coconut_match_temp_56) == 3 else _coconut_match_data_fields(_coconut_match_temp_56, Overlay, 'Overlay', 3)  #227 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_57[0]  #227 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_57[1]  #227 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_57[2]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_6 = True  #227 (line in Coconut source)
            if _coconut_match_check_6:  #227 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #227 (line in Coconut source)
                a = _coconut_match_set_name_a  #227 (line in Coconut source)
                b = _coconut_match_set_name_b  #227 (line in Coconut source)
                size = _coconut_match_set_name_size  #227 (line in Coconut source)

                return Overlay(  #227 (line in Coconut source)
                    weights(weight, a), weights(weight, b), size)  #228 (line in Coconut source)

        if not _coconut_match_check_6:  #230 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("grid" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("grid")  #230 (line in Coconut source)
                _coconut_match_set_name_grid = _coconut_match_temp_58  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_6 = True  #230 (line in Coconut source)
            if _coconut_match_check_6:  #230 (line in Coconut source)
                grid = _coconut_match_set_name_grid  #230 (line in Coconut source)

                return grid  #230 (line in Coconut source)






        if _coconut_match_check_6 is False:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def weights[A]', _coconut_match_args, _coconut_match_kwargs)  #216 (line in Coconut source)




if TYPE_CHECKING:  #236 (line in Coconut source)
    def _cells(x: int, y: int, grid: Grid) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, int, Value])]:  #236 (line in Coconut source)
        """Every value, and its column and row."""  #236 (line in Coconut source)

        if _coconut.isinstance(grid, Value):  #239 (line in Coconut source)
            cell = grid  #239 (line in Coconut source)
            return [(x, y, cell),]  #239 (line in Coconut source)
        if _coconut.isinstance(grid, Above):  #240 (line in Coconut source)
            _coconut_case_a_6 = grid.top  #240 (line in Coconut source)
            _coconut_case_b_6 = grid.bottom  #240 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _cells(x, y, _coconut_case_a_6), lambda: _cells(x, y + height(_coconut_case_a_6), _coconut_case_b_6))))  #240 (line in Coconut source)
        if _coconut.isinstance(grid, Beside):  #241 (line in Coconut source)
            _coconut_case_a_7 = grid.left  #241 (line in Coconut source)
            _coconut_case_b_7 = grid.right  #241 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _cells(x, y, _coconut_case_a_7), lambda: _cells(x + width(_coconut_case_a_7), y, _coconut_case_b_7))))  #241 (line in Coconut source)
        if _coconut.isinstance(grid, Overlay):  #242 (line in Coconut source)
            _coconut_case_a_8 = grid.over  #242 (line in Coconut source)
            _coconut_case_b_8 = grid.under  #242 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _cells(x, y, _coconut_case_a_8), lambda: _cells(x, y, _coconut_case_b_8))))  #242 (line in Coconut source)
        return []  #243 (line in Coconut source)


else:  #236 (line in Coconut source)
    @_coconut_match_params('3 x, y, grid', {"x": 'int', "y": 'int', "grid": 'Grid', "return": '_coconut.typing.Iterable[(_coconut.typing.Tuple[int, int, Value])]'})  #236 (line in Coconut source)
    def _cells(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)
        """Every value, and its column and row."""  #236 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #236 (line in Coconut source)
        if not _coconut_match_check_7:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("cell" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #239 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #239 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cell")  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, Value):  #239 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_59  #239 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_60  #239 (line in Coconut source)
                    _coconut_match_set_name_cell = _coconut_match_temp_61  #239 (line in Coconut source)
                    if not _coconut_match_kwargs:  #239 (line in Coconut source)
                        _coconut_match_check_7 = True  #239 (line in Coconut source)
            if _coconut_match_check_7:  #239 (line in Coconut source)
                x = _coconut_match_set_name_x  #239 (line in Coconut source)
                y = _coconut_match_set_name_y  #239 (line in Coconut source)
                cell = _coconut_match_set_name_cell  #239 (line in Coconut source)

                return [(x, y, cell),]  #239 (line in Coconut source)

        if not _coconut_match_check_7:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("y" not in _coconut_match_kwargs):  #240 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #240 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_args[1]  #240 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Above):  #240 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is Above and _coconut.len(_coconut_match_temp_62) == 3 else _coconut_match_data_fields(_coconut_match_temp_62, Above, 'Above', 3)  #240 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #240 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_63[0]  #240 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_63[1]  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_7 = True  #240 (line in Coconut source)
            if _coconut_match_check_7:  #240 (line in Coconut source)
                x = _coconut_match_set_name_x  #240 (line in Coconut source)
                y = _coconut_match_set_name_y  #240 (line in Coconut source)
                a = _coconut_match_set_name_a  #240 (line in Coconut source)
                b = _coconut_match_set_name_b  #240 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _cells(x, y, a), lambda: _cells(x, y + height(a), b))))  #240 (line in Coconut source)

        if not _coconut_match_check_7:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("y" not in _coconut_match_kwargs):  #241 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #241 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_args[1]  #241 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, Beside):  #241 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Beside and _coconut.len(_coconut_match_temp_64) == 3 else _coconut_match_data_fields(_coconut_match_temp_64, Beside, 'Beside', 3)  #241 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #241 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_65[0]  #241 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_65[1]  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_7 = True  #241 (line in Coconut source)
            if _coconut_match_check_7:  #241 (line in Coconut source)
                x = _coconut_match_set_name_x  #241 (line in Coconut source)
                y = _coconut_match_set_name_y  #241 (line in Coconut source)
                a = _coconut_match_set_name_a  #241 (line in Coconut source)
                b = _coconut_match_set_name_b  #241 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _cells(x, y, a), lambda: _cells(x + width(a), y, b))))  #241 (line in Coconut source)

        if not _coconut_match_check_7:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs) and ("y" not in _coconut_match_kwargs):  #242 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #242 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_args[1]  #242 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2]  #242 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Overlay):  #242 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Overlay and _coconut.len(_coconut_match_temp_66) == 3 else _coconut_match_data_fields(_coconut_match_temp_66, Overlay, 'Overlay', 3)  #242 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #242 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_67[0]  #242 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_67[1]  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_7 = True  #242 (line in Coconut source)
            if _coconut_match_check_7:  #242 (line in Coconut source)
                x = _coconut_match_set_name_x  #242 (line in Coconut source)
                y = _coconut_match_set_name_y  #242 (line in Coconut source)
                a = _coconut_match_set_name_a  #242 (line in Coconut source)
                b = _coconut_match_set_name_b  #242 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _cells(x, y, a), lambda: _cells(x, y, b))))  #242 (line in Coconut source)

        if not _coconut_match_check_7:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 3:  #243 (line in Coconut source)
                if not _coconut_match_kwargs:  #243 (line in Coconut source)
                    _coconut_match_check_7 = True  #243 (line in Coconut source)
            if _coconut_match_check_7:  #243 (line in Coconut source)

                return []  #243 (line in Coconut source)



        if _coconut_match_check_7 is False:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cells', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)




class _Tracks(_coconut.NamedTuple("_Tracks", [("sizes", '_coconut.typing.Sequence[float]'), ("weights", '_coconut.typing.Sequence[float]')])):  #246 (line in Coconut source)
    """How big columns (or rows) have to be, and how much they get of what's left."""  #247 (line in Coconut source)

    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('sizes', 'weights')  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        sizes: _coconut.typing.Sequence[float]  #246 (line in Coconut source)
        weights: _coconut.typing.Sequence[float]  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sizes, weights,) = _coconut.data_field_getters(2)  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)

    def borders(self, room: float) -> _coconut.typing.Sequence[float]:  #249 (line in Coconut source)
        """Where each of them starts, and where the last one ends."""  #250 (line in Coconut source)
        total = sum(self.weights)  #251 (line in Coconut source)
        extra = (room - sum(self.sizes)) / total if total else 0  #252 (line in Coconut source)
        return tuple(  #253 (line in Coconut source)
            scan((_coconut.operator.add), (size + extra * w for size, w in zip(self.sizes, self.weights)), 0))  #254 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sizes', 'weights'))  #253 (line in Coconut source)

def _tracks(amount: int, sized: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int, float, float])]) -> _Tracks:  #258 (line in Coconut source)
    """From each cell's place, span, size, and weight; what spans several isn't counted."""  #259 (line in Coconut source)
    alone = [(at, size, weight) for at, span, size, weight in sized if span == 1]  #260 (line in Coconut source)
    return _Tracks([  #261 (line in Coconut source)
            max((size for at, size, _ in alone if at == i), default=0)  #263 (line in Coconut source)
            for i in range(amount)], [  #264 (line in Coconut source)
            max((weight for at, _, weight in alone if at == i), default=0)  #267 (line in Coconut source)
            for i in range(amount)])  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tracks)  #258 (line in Coconut source)


@do  #273 (line in Coconut source)
@_coconut_lazy_annotated  #274 (line in Coconut source)
async def _sizes(grid: Grid[Renderable]) -> BackendProgram[(_coconut.typing.Tuple[_Tracks, _Tracks])]:  #274 (line in Coconut source)
    cells = tuple(_cells(0, 0, grid))  #275 (line in Coconut source)
    if TYPE_CHECKING:  #276 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(cell.value.minsize) for [_coconut_wildcard, _coconut_wildcard, cell] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #276 (line in Coconut source)
    else:  #276 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #276 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_set_name_cell = _coconut.unmatched  #276 (line in Coconut source)
                cell = _coconut.unmatched  #276 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #276 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #276 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, _, cell))', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)
            _coconut_match_temp_68 = _coconut_match_args[0]  #276 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_68, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_68) == 3)):  #276 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, _, cell))', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)
            _coconut_match_set_name_cell = _coconut_match_temp_68[2]  #276 (line in Coconut source)
            if _coconut_match_kwargs:  #276 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, _, cell))', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)
            cell = _coconut_match_set_name_cell  #276 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types)):  #276 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, _, cell))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #276 (line in Coconut source)
            return cell.value.minsize  #276 (line in Coconut source)

    sizes: _coconut.typing.Sequence[RectSize] = await traverse((((lambda _coconut_lambda_arg_0: ([(cell.value.minsize) for [_coconut_wildcard, _coconut_wildcard, cell] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), cells)  #276 (line in Coconut source)
    sized = [  #277 (line in Coconut source)
        (x, y, cell.span, size, cell.weight) for (x, y, cell), size in zip(cells, sizes)]  #278 (line in Coconut source)
    return pure((  #280 (line in Coconut source)
        _tracks(  #281 (line in Coconut source)
            width(grid),  #282 (line in Coconut source)
            [(x, span[0], size[0], weight[0]) for x, _, span, size, weight in sized]),  #283 (line in Coconut source)
        _tracks(  #285 (line in Coconut source)
            height(grid),  #286 (line in Coconut source)
            [(y, span[1], size[1], weight[1]) for _, y, span, size, weight in sized])))  #287 (line in Coconut source)



_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #292 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def gridToRenderable(grid: Grid[Renderable[_coconut_typevar_A_15]]) -> Renderable[_coconut_typevar_A_15]:  #292 (line in Coconut source)
    """
    gridToRenderable :: Grid (Renderable a) -> Renderable a
    """  #295 (line in Coconut source)
    if TYPE_CHECKING:  #296 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((sum(columns.sizes), sum(rows.sizes))) for [columns, rows] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #298 (line in Coconut source)
    else:  #296 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #296 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
            if TYPE_CHECKING:  #296 (line in Coconut source)
                _coconut_match_set_name_columns = _coconut.unmatched  #296 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut.unmatched  #296 (line in Coconut source)
                columns = _coconut.unmatched  #296 (line in Coconut source)
                rows = _coconut.unmatched  #296 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #296 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((columns, rows))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
            _coconut_match_temp_69 = _coconut_match_args[0]  #296 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_69, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_69) == 2)):  #296 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((columns, rows))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
            _coconut_match_set_name_columns = _coconut_match_temp_69[0]  #296 (line in Coconut source)
            _coconut_match_set_name_rows = _coconut_match_temp_69[1]  #296 (line in Coconut source)
            if _coconut_match_kwargs:  #296 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((columns, rows))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
            columns = _coconut_match_set_name_columns  #296 (line in Coconut source)
            rows = _coconut_match_set_name_rows  #296 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #296 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((columns, rows))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)
            return (sum(columns.sizes), sum(rows.sizes))  #298 (line in Coconut source)

    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #296 (line in Coconut source)
        if TYPE_CHECKING:  #296 (line in Coconut source)
            size = _coconut.typing.cast(_coconut.typing.Any, None)  #296 (line in Coconut source)
        else:  #296 (line in Coconut source)
            try: size = _coconut_lambda_locals_0['size'] if 'size' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #296 (line in Coconut source)
            except _coconut.NameError: pass  #296 (line in Coconut source)
        if TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_draw(  #302 (line in Coconut source)
                            columns.borders(size[0]), rows.borders(size[1]), 0, 0, grid)) for [columns, rows] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #303 (line in Coconut source)
        else:  #296 (line in Coconut source)
            @_coconut_tco  #296 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #296 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
                if TYPE_CHECKING:  #296 (line in Coconut source)
                    _coconut_match_set_name_columns = _coconut.unmatched  #296 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut.unmatched  #296 (line in Coconut source)
                    columns = _coconut.unmatched  #296 (line in Coconut source)
                    rows = _coconut.unmatched  #296 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #296 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((columns, rows))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #296 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_70, _coconut.list) or _coconut.isinstance(_coconut_match_temp_70, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_70, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_70) == 2)):  #296 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((columns, rows))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
                _coconut_match_set_name_columns = _coconut_match_temp_70[0]  #296 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut_match_temp_70[1]  #296 (line in Coconut source)
                if _coconut_match_kwargs:  #296 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((columns, rows))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
                columns = _coconut_match_set_name_columns  #296 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #296 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_70, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_70, _coconut.str_like_types)):  #296 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((columns, rows))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)
                return _coconut_tail_call_of(_draw)(  #302 (line in Coconut source)
                                columns.borders(size[0]), rows.borders(size[1]), 0, 0, grid)  #303 (line in Coconut source)

        return _coconut_lambda_2  #296 (line in Coconut source)
    return _coconut_tail_call_of(Renderable)(  #296 (line in Coconut source)
        _sizes(grid).__fmap__(  #297 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((sum(columns.sizes), sum(rows.sizes))) for [columns, rows] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))),  #298 (line in Coconut source)
        lambda size: _sizes(grid).__bind__((  #300 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(_draw(  #302 (line in Coconut source)
                    columns.borders(size[0]), rows.borders(size[1]), 0, 0, grid)) for  #303 (line in Coconut source)
                [columns, rows] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: size, )))))))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gridToRenderable)  #292 (line in Coconut source)


if TYPE_CHECKING:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    def _draw(xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float], i: int, j: int, grid: Grid[Renderable]) -> BackendProgram[PickFn[T.Any]]:  #310 (line in Coconut source)

        if _coconut.isinstance(grid, Value) and _coconut.isinstance(grid.span, _coconut.abc.Sequence) and not _coconut.isinstance(grid.span, (_coconut.str, _coconut.bytes)) and _coconut.len(grid.span) == 2 and _coconut.bool():  #318 (line in Coconut source)
            r = grid.value  #318 (line in Coconut source)
            across = grid.span[0]  # pyright: ignore[reportGeneralTypeIssues]  #318 (line in Coconut source)
            down = grid.span[1]  # pyright: ignore[reportGeneralTypeIssues]  #318 (line in Coconut source)
            return _draw_cell(  #318 (line in Coconut source)
                r,  #319 (line in Coconut source)
                Point(xs[i], ys[j]),  #320 (line in Coconut source)
                Point(xs[min(i + across, len(xs) - 1)], ys[min(j + down, len(ys) - 1)]))  #321 (line in Coconut source)
        if _coconut.isinstance(grid, Above):  #323 (line in Coconut source)
            _coconut_case_a_9 = grid.top  #323 (line in Coconut source)
            _coconut_case_b_9 = grid.bottom  #323 (line in Coconut source)
            return _both(  #323 (line in Coconut source)
                lambda _, y: y < ys[j + height(_coconut_case_a_9)],  #324 (line in Coconut source)
                _draw(xs, ys, i, j, _coconut_case_a_9),  #325 (line in Coconut source)
                _draw(xs, ys, i, j + height(_coconut_case_a_9), _coconut_case_b_9))  #326 (line in Coconut source)
        if _coconut.isinstance(grid, Beside):  #328 (line in Coconut source)
            _coconut_case_a_10 = grid.left  #328 (line in Coconut source)
            _coconut_case_b_10 = grid.right  #328 (line in Coconut source)
            return _both(  #328 (line in Coconut source)
                lambda x, _: x < xs[i + width(_coconut_case_a_10)],  #329 (line in Coconut source)
                _draw(xs, ys, i, j, _coconut_case_a_10),  #330 (line in Coconut source)
                _draw(xs, ys, i + width(_coconut_case_a_10), j, _coconut_case_b_10))  #331 (line in Coconut source)
        if _coconut.isinstance(grid, Overlay):  #333 (line in Coconut source)
            _coconut_case_a_11 = grid.over  #334 (line in Coconut source)
            _coconut_case_b_11 = grid.under  #334 (line in Coconut source)
            return _draw(xs, ys, i, j, _coconut_case_b_11).__bind__(  #333 (line in Coconut source)
                lambda under: _draw(xs, ys, i, j, _coconut_case_a_11).__fmap__(lambda over: lambda p: over(p).__alt__(under(p))))  #334 (line in Coconut source)
        return pure(nullPickFn)  #336 (line in Coconut source)


else:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    @_coconut_match_params('5 xs, ys, i, j, grid', {"xs": '_coconut.typing.Sequence[float]', "ys": '_coconut.typing.Sequence[float]', "i": 'int', "j": 'int', "grid": 'Grid[Renderable]', "return": 'BackendProgram[PickFn[T.Any]]'})  #310 (line in Coconut source)
    def _draw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #310 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #310 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #310 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #310 (line in Coconut source)
        if not _coconut_match_check_8:  #318 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("xs" not in _coconut_match_kwargs) and ("ys" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("j" not in _coconut_match_kwargs):  #318 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #318 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_args[1]  #318 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[2]  #318 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_args[3]  #318 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[4]  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_71, Value):  #318 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Value and _coconut.len(_coconut_match_temp_71) == 3 else _coconut_match_data_fields(_coconut_match_temp_71, Value, 'Value', 3)  #318 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #318 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_72[0]  #318 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_temp_72[1]  #318 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_73, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_73) == 2):  #318 (line in Coconut source)
                            _coconut_match_set_name_across = _coconut_match_temp_73[0]  #318 (line in Coconut source)
                            _coconut_match_set_name_down = _coconut_match_temp_73[1]  #318 (line in Coconut source)
                            if not _coconut_match_kwargs:  #318 (line in Coconut source)
                                _coconut_match_check_8 = True  #318 (line in Coconut source)
            if _coconut_match_check_8:  #318 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #318 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #318 (line in Coconut source)
                i = _coconut_match_set_name_i  #318 (line in Coconut source)
                j = _coconut_match_set_name_j  #318 (line in Coconut source)
                r = _coconut_match_set_name_r  #318 (line in Coconut source)
                across = _coconut_match_set_name_across  #318 (line in Coconut source)
                down = _coconut_match_set_name_down  #318 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types)):  #318 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(xs, ys, i, j, Value(r, (across, down), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #318 (line in Coconut source)

                return _coconut_tail_call_of(_draw_cell)(  #318 (line in Coconut source)
                    r,  #319 (line in Coconut source)
                    Point(xs[i], ys[j]),  #320 (line in Coconut source)
                    Point(xs[min(i + across, len(xs) - 1)], ys[min(j + down, len(ys) - 1)]))  #321 (line in Coconut source)

        if not _coconut_match_check_8:  #323 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("xs" not in _coconut_match_kwargs) and ("ys" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("j" not in _coconut_match_kwargs):  #323 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #323 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_args[1]  #323 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[2]  #323 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_args[3]  #323 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[4]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, Above):  #323 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is Above and _coconut.len(_coconut_match_temp_74) == 3 else _coconut_match_data_fields(_coconut_match_temp_74, Above, 'Above', 3)  #323 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #323 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_75[0]  #323 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_75[1]  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_8 = True  #323 (line in Coconut source)
            if _coconut_match_check_8:  #323 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #323 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #323 (line in Coconut source)
                i = _coconut_match_set_name_i  #323 (line in Coconut source)
                j = _coconut_match_set_name_j  #323 (line in Coconut source)
                a = _coconut_match_set_name_a  #323 (line in Coconut source)
                b = _coconut_match_set_name_b  #323 (line in Coconut source)

                return _coconut_tail_call_of(_both)(  #323 (line in Coconut source)
                    lambda _, y: y < ys[j + height(a)],  #324 (line in Coconut source)
                    _draw(xs, ys, i, j, a),  #325 (line in Coconut source)
                    _draw(xs, ys, i, j + height(a), b))  #326 (line in Coconut source)

        if not _coconut_match_check_8:  #328 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("xs" not in _coconut_match_kwargs) and ("ys" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("j" not in _coconut_match_kwargs):  #328 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #328 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_args[1]  #328 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[2]  #328 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_args[3]  #328 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[4]  #328 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Beside):  #328 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is Beside and _coconut.len(_coconut_match_temp_76) == 3 else _coconut_match_data_fields(_coconut_match_temp_76, Beside, 'Beside', 3)  #328 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #328 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_77[0]  #328 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_77[1]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_8 = True  #328 (line in Coconut source)
            if _coconut_match_check_8:  #328 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #328 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #328 (line in Coconut source)
                i = _coconut_match_set_name_i  #328 (line in Coconut source)
                j = _coconut_match_set_name_j  #328 (line in Coconut source)
                a = _coconut_match_set_name_a  #328 (line in Coconut source)
                b = _coconut_match_set_name_b  #328 (line in Coconut source)

                return _coconut_tail_call_of(_both)(  #328 (line in Coconut source)
                    lambda x, _: x < xs[i + width(a)],  #329 (line in Coconut source)
                    _draw(xs, ys, i, j, a),  #330 (line in Coconut source)
                    _draw(xs, ys, i + width(a), j, b))  #331 (line in Coconut source)

        if not _coconut_match_check_8:  #333 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("xs" not in _coconut_match_kwargs) and ("ys" not in _coconut_match_kwargs) and ("i" not in _coconut_match_kwargs) and ("j" not in _coconut_match_kwargs):  #333 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #333 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_args[1]  #333 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[2]  #333 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_match_args[3]  #333 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[4]  #333 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, Overlay):  #333 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is Overlay and _coconut.len(_coconut_match_temp_78) == 3 else _coconut_match_data_fields(_coconut_match_temp_78, Overlay, 'Overlay', 3)  #333 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #333 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_79[0]  #333 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_79[1]  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_8 = True  #333 (line in Coconut source)
            if _coconut_match_check_8:  #333 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #333 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #333 (line in Coconut source)
                i = _coconut_match_set_name_i  #333 (line in Coconut source)
                j = _coconut_match_set_name_j  #333 (line in Coconut source)
                a = _coconut_match_set_name_a  #333 (line in Coconut source)
                b = _coconut_match_set_name_b  #333 (line in Coconut source)

                return _coconut_tail_call_of(_draw(xs, ys, i, j, b).__bind__)(  #333 (line in Coconut source)
                    lambda under: _draw(xs, ys, i, j, a).__fmap__(lambda over: lambda p: over(p).__alt__(under(p))))  #334 (line in Coconut source)

        if not _coconut_match_check_8:  #336 (line in Coconut source)
            if _coconut_match_args_len == 5:  #336 (line in Coconut source)
                if not _coconut_match_kwargs:  #336 (line in Coconut source)
                    _coconut_match_check_8 = True  #336 (line in Coconut source)
            if _coconut_match_check_8:  #336 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nullPickFn)  #336 (line in Coconut source)



        if _coconut_match_check_8 is False:  #310 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _draw', _coconut_match_args, _coconut_match_kwargs)  #310 (line in Coconut source)




@_coconut_tco  #339 (line in Coconut source)
def _both(  #339 (line in Coconut source)
    first: _coconut.typing.Callable[[float, float], bool],  #340 (line in Coconut source)
    a: BackendProgram,  #341 (line in Coconut source)
    b: BackendProgram  #342 (line in Coconut source)
    ) -> BackendProgram[PickFn[T.Any]]:  #343 (line in Coconut source)
    return _coconut_tail_call_of(a.__bind__)(  #344 (line in Coconut source)
        lambda pick_a: b.__fmap__(lambda pick_b: lambda p: (pick_a if first(p.x, p.y) else pick_b)(p)))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #339 (line in Coconut source)


@do  #349 (line in Coconut source)
@_coconut_lazy_annotated  #350 (line in Coconut source)
async def _draw_cell(  #350 (line in Coconut source)
    r: Renderable,  #351 (line in Coconut source)
    start: Point,  #352 (line in Coconut source)
    end: Point  #353 (line in Coconut source)
    ) -> BackendProgram[PickFn[T.Any]]:  #354 (line in Coconut source)
    p = await alignFillPoint(start)  #355 (line in Coconut source)
    q = await alignFillPoint(end)  #356 (line in Coconut source)
    pick = await withTranslation(p, r.render((q.x - p.x, q.y - p.y)))  #357 (line in Coconut source)
    return pure(lambda at: pick(Point(at.x - p.x, at.y - p.y)))  #358 (line in Coconut source)



__all__ = [  #361 (line in Coconut source)
    "Span",  #362 (line in Coconut source)
    "SpaceWeight",  #363 (line in Coconut source)
    "Grid",  #364 (line in Coconut source)
    "Value",  #365 (line in Coconut source)
    "Above",  #366 (line in Coconut source)
    "Beside",  #367 (line in Coconut source)
    "Overlay",  #368 (line in Coconut source)
    "Empty",  #369 (line in Coconut source)
    "Null",  #370 (line in Coconut source)
    "width",  #371 (line in Coconut source)
    "height",  #372 (line in Coconut source)
    "tval",  #373 (line in Coconut source)
    "tspan",  #374 (line in Coconut source)
    "empty",  #375 (line in Coconut source)
    "nullt",  #376 (line in Coconut source)
    "above",  #377 (line in Coconut source)
    "beside",  #378 (line in Coconut source)
    "overlay",  #379 (line in Coconut source)
    "aboveN",  #380 (line in Coconut source)
    "besideN",  #381 (line in Coconut source)
    "wideAbove",  #382 (line in Coconut source)
    "aboveWide",  #383 (line in Coconut source)
    "tallBeside",  #384 (line in Coconut source)
    "besideTall",  #385 (line in Coconut source)
    "fullOverlayUnder",  #386 (line in Coconut source)
    "fullOverlayOver",  #387 (line in Coconut source)
    "weights",  #388 (line in Coconut source)
    "gridToRenderable"]  #389 (line in Coconut source)

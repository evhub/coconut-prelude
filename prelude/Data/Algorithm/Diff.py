#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9ab5e325

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Data/Algorithm/Diff.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Algorithm.Diff (the Diff package): what changed between two sequences.

    getDiff("abc", "abd")           # [Both("a", "a"), Both("b", "b"), First("c"), Second("d")]
    getGroupedDiff("abc", "abd")    # [Both(["a", "b"], ["a", "b"]), First(["c"]), Second(["d"])]

It uses Myers's algorithm, which takes O(n * d) steps for n elements with d
differences, and finds as few differences as there can be. As in Haskell, a
diff of strs is a diff of lists of characters; see Data.Algorithm.DiffOutput
for lines.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
from itertools import groupby as _groupby  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #17 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_PolyDiff: 'PolyDiff[_coconut.typing.Any, _coconut.typing.Any]'  #17 (line in Coconut source)
class _coconut_union_PolyDiff(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #17 (line in Coconut source)
    """
    data PolyDiff a b = First a | Second b | Both a b
    -- elements that are only in the first sequence, only in the second, or
    --  in both; it's a Functor (over what's from the second) and a Bifunctor
    """  #22 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_PolyDiff[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PolyDiff[_coconut.typing.Any, _coconut.typing.Any]]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('First', 'Second', 'Both')  #17 (line in Coconut source)

    @_coconut_tco  #27 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[First[_coconut_typevar_A_0, _coconut_typevar_B_0], Second[_coconut_typevar_A_0, _coconut_typevar_B_0], Both[_coconut_typevar_A_0, _coconut_typevar_B_0]], func: T.Any) -> PolyDiff[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
        return _coconut_tail_call_of(self.__bimap__)(ident, func)  #27 (line in Coconut source)


    if TYPE_CHECKING:  #29 (line in Coconut source)
        def __bimap__(self: _coconut.typing.Union[First[_coconut_typevar_A_0, _coconut_typevar_B_0], Second[_coconut_typevar_A_0, _coconut_typevar_B_0], Both[_coconut_typevar_A_0, _coconut_typevar_B_0]], f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> PolyDiff[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #29 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #29 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[First[_coconut_typevar_A_0, _coconut_typevar_B_0], Second[_coconut_typevar_A_0, _coconut_typevar_B_0], Both[_coconut_typevar_A_0, _coconut_typevar_B_0]], f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #29 (line in Coconut source)
            if _coconut.isinstance(self, First) or _coconut.isinstance(self, Second) or _coconut.isinstance(self, Both):  #29 (line in Coconut source)
                pass  #29 (line in Coconut source)
            else:  #29 (line in Coconut source)
                _coconut.match_must_be_total(self)  #29 (line in Coconut source)

    else:  #29 (line in Coconut source)
        @_coconut_match_params('1 self, f, g', {"f": '_coconut.typing.Callable[[T.Any], T.Any]', "g": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'PolyDiff[T.Any, T.Any]'}, classdict=_coconut.locals())  #29 (line in Coconut source)
        def __bimap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #29 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #29 (line in Coconut source)
            if TYPE_CHECKING:  #29 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #29 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
            if not _coconut_match_check_0:  #31 (line in Coconut source)
                if TYPE_CHECKING:  #31 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #31 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #31 (line in Coconut source)
                    a = _coconut_sentinel  #31 (line in Coconut source)
                    f = _coconut_sentinel  #31 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("f" not in _coconut_match_kwargs):  #31 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #31 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[1]  #31 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, First):  #31 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is First and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, First, 'First', 1)  #31 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #31 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_1[0]  #31 (line in Coconut source)
                            if not _coconut_match_kwargs:  #31 (line in Coconut source)
                                _coconut_match_check_0 = True  #31 (line in Coconut source)
                if _coconut_match_check_0:  #31 (line in Coconut source)
                    a = _coconut_match_set_name_a  #31 (line in Coconut source)
                    f = _coconut_match_set_name_f  #31 (line in Coconut source)

                    return First(f(a))  #31 (line in Coconut source)

            if not _coconut_match_check_0:  #32 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
                if TYPE_CHECKING:  #32 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #32 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #32 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #32 (line in Coconut source)
                    b = _coconut_sentinel  #32 (line in Coconut source)
                    g = _coconut_sentinel  #32 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #32 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #32 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Second):  #32 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Second and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Second, 'Second', 1)  #32 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_3  #32 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #32 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_4[0]  #32 (line in Coconut source)
                            if not _coconut_match_kwargs:  #32 (line in Coconut source)
                                _coconut_match_check_0 = True  #32 (line in Coconut source)
                if _coconut_match_check_0:  #32 (line in Coconut source)
                    b = _coconut_match_set_name_b  #32 (line in Coconut source)
                    g = _coconut_match_set_name_g  #32 (line in Coconut source)

                    return Second(g(b))  #32 (line in Coconut source)

            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
                if TYPE_CHECKING:  #33 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #33 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #33 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #33 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #33 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_sentinel  #33 (line in Coconut source)
                    a = _coconut_sentinel  #33 (line in Coconut source)
                    b = _coconut_sentinel  #33 (line in Coconut source)
                    f = _coconut_sentinel  #33 (line in Coconut source)
                    g = _coconut_sentinel  #33 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("g" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #33 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("f")  #33 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("g")  #33 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Both):  #33 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Both and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, Both, 'Both', 2)  #33 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_6  #33 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_7  #33 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #33 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_8[0]  #33 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_8[1]  #33 (line in Coconut source)
                            if not _coconut_match_kwargs:  #33 (line in Coconut source)
                                _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    a = _coconut_match_set_name_a  #33 (line in Coconut source)
                    b = _coconut_match_set_name_b  #33 (line in Coconut source)
                    f = _coconut_match_set_name_f  #33 (line in Coconut source)
                    g = _coconut_match_set_name_g  #33 (line in Coconut source)

                    return Both(f(a), g(b))  #33 (line in Coconut source)


#: type Diff a = PolyDiff a a

            if _coconut_match_check_0 is False:  #29 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bimap__:', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #17 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PolyDiff'))(_coconut_union_PolyDiff)  #17 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #23 (line in Coconut source)
        __match_args__ = ('first',)  #23 (line in Coconut source)
        def __new__(cls, first: '_coconut_typevar_A_0') -> 'First[_coconut_typevar_A_0, _coconut.typing.Any]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def first(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.typing.NamedTuple("First", [("first", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class First(_coconut_union_PolyDiff[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut_data_fields_First[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('first',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        first: _coconut_typevar_A_0  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first',))  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_Second(_coconut.typing.Tuple['_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #24 (line in Coconut source)
        __match_args__ = ('second',)  #24 (line in Coconut source)
        def __new__(cls, second: '_coconut_typevar_B_0') -> 'Second[_coconut.typing.Any, _coconut_typevar_B_0]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def second(self) -> '_coconut_typevar_B_0':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_Second(_coconut.typing.NamedTuple("Second", [("second", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class Second(_coconut_union_PolyDiff[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut_data_fields_Second[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('second',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        second: _coconut_typevar_B_0  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (second,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('second',))  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_Both(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #25 (line in Coconut source)
        __match_args__ = ('first', 'second')  #25 (line in Coconut source)
        def __new__(cls, first: '_coconut_typevar_A_0', second: '_coconut_typevar_B_0'):  #25 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def first(self) -> '_coconut_typevar_A_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def second(self) -> '_coconut_typevar_B_0':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_Both(_coconut.typing.NamedTuple("Both", [("first", '_coconut_typevar_A_0'), ("second", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class Both(_coconut_union_PolyDiff[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut_data_fields_Both[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('first', 'second')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        first: _coconut_typevar_A_0  #25 (line in Coconut source)
        second: _coconut_typevar_B_0  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #25 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    PolyDiff = _coconut.typing.Union[First[_coconut_typevar_A_0, _coconut_typevar_B_0], Second[_coconut_typevar_A_0, _coconut_typevar_B_0], Both[_coconut_typevar_A_0, _coconut_typevar_B_0]]  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_PolyDiff.__union_variants__ = (First, Second, Both)  #17 (line in Coconut source)
    _coconut_union_PolyDiff.__union__ = _coconut_union_PolyDiff  #17 (line in Coconut source)
    PolyDiff = _coconut_union_PolyDiff  #17 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    Diff = _coconut.TypeAliasType("Diff", 'PolyDiff[_coconut_typevar_A_1, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    Diff = _coconut_type_alias('Diff', 'PolyDiff[_coconut_typevar_A_1, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #37 (line in Coconut source)



class _Path(_coconut.typing.NamedTuple("_Path", [("i", 'int'), ("j", 'int'), ("steps", 'T.Any')])):  #40 (line in Coconut source)
    """
    How far a path through both sequences has gone in each, and its steps
    that weren't along a diagonal, latest first: (is it in the first?, rest).
    """  #44 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('i', 'j', 'steps')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        i: int  #40 (line in Coconut source)
        j: int  #40 (line in Coconut source)
        steps: T.Any  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (i, j, steps,) = _coconut.data_field_getters(3)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    def __new__(cls, i: int, j: int, steps: T.Any=()):  #40 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (i, j, steps))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #40 (line in Coconut source)
        _field_defaults = {"steps": __new__.__defaults__[0]}  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('i', 'j', 'steps'))  #40 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def _snake(same: _coconut.typing.Callable[[int, int], bool], path: _Path) -> _Path:  #47 (line in Coconut source)
    """path, along the diagonal for as long as the sequences are the same."""  #48 (line in Coconut source)
    while True:  #47 (line in Coconut source)
        if same(path.i, path.j):  #49 (line in Coconut source)
            try:  #50 (line in Coconut source)
                _coconut_tre_check_0 = _snake is _coconut_recursive_func_0  #50 (line in Coconut source)
            except _coconut.NameError:  #50 (line in Coconut source)
                _coconut_tre_check_0 = False  #50 (line in Coconut source)
            if _coconut_tre_check_0:  #50 (line in Coconut source)
                (same, path,) = (same, _Path(path.i + 1, path.j + 1, path.steps),)  #50 (line in Coconut source)
                continue  #50 (line in Coconut source)
            else:  #50 (line in Coconut source)
                return _coconut_tail_call_of(_snake)(same, _Path(path.i + 1, path.j + 1, path.steps))  #50 (line in Coconut source)

        return path  #51 (line in Coconut source)
        return None  #47 (line in Coconut source)


_coconut_recursive_func_0 = _snake  #47 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_snake)  #47 (line in Coconut source)


def _furthest(p: _Path, q: _Path) -> _Path:  #54 (line in Coconut source)
    """The one of two paths on the same diagonal that's gone further."""  #55 (line in Coconut source)
    return q if q.i > p.i else p  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_furthest)  #54 (line in Coconut source)


def _next_front(same: _coconut.typing.Callable[[int, int], bool], front: _coconut.typing.Sequence[_Path]) -> _coconut.typing.Sequence[_Path]:  #59 (line in Coconut source)
    """The furthest paths on each diagonal with one more difference."""  #60 (line in Coconut source)
    _coconut_where_lefts_0 = [_Path(i + 1, j, (True, steps)) for i, j, steps in front]  #62 (line in Coconut source)
    _coconut_where_rights_0 = [_Path(i, j + 1, (False, steps)) for i, j, steps in front]  #63 (line in Coconut source)


    return [_snake(same, step) for step in _coconut_where_lefts_0[:1] + list(map(_furthest, _coconut_where_rights_0, _coconut_where_lefts_0[1:])) + _coconut_where_rights_0[-1:]]  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_front)  #59 (line in Coconut source)


def _edits(steps: T.Any) -> T.List[bool]:  #66 (line in Coconut source)
    """The steps of a path, in order."""  #67 (line in Coconut source)
    return list(unfold(lambda rest: (rest[0], rest[1]) if rest else None, steps))[::-1]  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edits)  #66 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def getDiffBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B_1], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_2], ys: _coconut.typing.Iterable[_coconut_typevar_B_1]) -> T.List[PolyDiff[_coconut_typevar_A_2, _coconut_typevar_B_1]]:  #71 (line in Coconut source)
    """
    getDiffBy :: (a -> b -> Bool) -> [a] -> [b] -> [PolyDiff a b]
    """  #74 (line in Coconut source)
    firsts = list(xs)  #75 (line in Coconut source)
    seconds = list(ys)  #76 (line in Coconut source)
    n = len(firsts)  #77 (line in Coconut source)
    m = len(seconds)  #78 (line in Coconut source)

    @_coconut_tco  #80 (line in Coconut source)
    def same(i: int, j: int) -> bool:  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            return i < n and j < m and eq(firsts[i], seconds[j])  #80 (line in Coconut source)
        else:  #80 (line in Coconut source)
            _coconut_tail_operand_0 = i < n  #80 (line in Coconut source)
            if not _coconut_tail_operand_0:  #80 (line in Coconut source)
                return _coconut_tail_operand_0  #80 (line in Coconut source)
            _coconut_tail_operand_0 = j < m  #80 (line in Coconut source)
            if not _coconut_tail_operand_0:  #80 (line in Coconut source)
                return _coconut_tail_operand_0  #80 (line in Coconut source)
            return _coconut_tail_call_of(eq)(firsts[i], seconds[j])  #80 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #80 (line in Coconut source)


    fronts = iterate(_coconut_partial(_next_front, same), [_snake(same, _Path(0, 0)),])  #82 (line in Coconut source)
    shortest = next((path for front in fronts for path in front if path.i == n and path.j == m))  #83 (line in Coconut source)

    @_coconut_tco  #85 (line in Coconut source)
    def along(i: int, j: int, edits: T.Iterator[bool], done: T.Any) -> T.Any:  #85 (line in Coconut source)
        while True:  #85 (line in Coconut source)
            if same(i, j):  #86 (line in Coconut source)
                try:  #87 (line in Coconut source)
                    _coconut_tre_check_0 = along is _coconut_recursive_func_1  #87 (line in Coconut source)
                except _coconut.NameError:  #87 (line in Coconut source)
                    _coconut_tre_check_0 = False  #87 (line in Coconut source)
                if _coconut_tre_check_0:  #87 (line in Coconut source)
                    (i, j, edits, done,) = (i + 1, j + 1, edits, (Both(firsts[i], seconds[j]), done),)  #87 (line in Coconut source)
                    continue  #87 (line in Coconut source)
                else:  #87 (line in Coconut source)
                    return _coconut_tail_call_of(along)(i + 1, j + 1, edits, (Both(firsts[i], seconds[j]), done))  #87 (line in Coconut source)

            _coconut_case_match_to_0 = next(edits, None)  #88 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #89 (line in Coconut source)
            if _coconut_case_match_to_0 is None:  #89 (line in Coconut source)
                _coconut_case_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
                return done  #90 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #91 (line in Coconut source)
                if TYPE_CHECKING:  #91 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #91 (line in Coconut source)
                if _coconut_case_match_to_0 is True:  #91 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #91 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #91 (line in Coconut source)
                    try:  #92 (line in Coconut source)
                        _coconut_tre_check_0 = along is _coconut_recursive_func_1  #92 (line in Coconut source)
                    except _coconut.NameError:  #92 (line in Coconut source)
                        _coconut_tre_check_0 = False  #92 (line in Coconut source)
                    if _coconut_tre_check_0:  #92 (line in Coconut source)
                        (i, j, edits, done,) = (i + 1, j, edits, (First(firsts[i]), done),)  #92 (line in Coconut source)
                        continue  #92 (line in Coconut source)
                    else:  #92 (line in Coconut source)
                        return _coconut_tail_call_of(along)(i + 1, j, edits, (First(firsts[i]), done))  #92 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #93 (line in Coconut source)
                try:  #94 (line in Coconut source)
                    _coconut_tre_check_0 = along is _coconut_recursive_func_1  #94 (line in Coconut source)
                except _coconut.NameError:  #94 (line in Coconut source)
                    _coconut_tre_check_0 = False  #94 (line in Coconut source)
                if _coconut_tre_check_0:  #94 (line in Coconut source)
                    (i, j, edits, done,) = (i, j + 1, edits, (Second(seconds[j]), done),)  #94 (line in Coconut source)
                    continue  #94 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    return _coconut_tail_call_of(along)(i, j + 1, edits, (Second(seconds[j]), done))  #94 (line in Coconut source)

            return None  #85 (line in Coconut source)
    _coconut_recursive_func_1 = along  #85 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(along, None, lambda: {"int": lambda: int, "T": lambda: T, "bool": lambda: bool})  #85 (line in Coconut source)


    return _coconut_tail_call_of(_edits)(along(0, 0, iter(_edits(shortest.steps)), ()))  # type: ignore  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDiffBy)  #71 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def getDiff(xs: _coconut.typing.Iterable[_coconut_typevar_A_3], ys: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> T.List[Diff[_coconut_typevar_A_3]]:  #99 (line in Coconut source)
    """
    getDiff :: Eq a => [a] -> [a] -> [Diff a]
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(getDiffBy)((_coconut.operator.eq), xs, ys)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDiff)  #99 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    def _grouped(run: T.List[T.Any]) -> PolyDiff[T.List[T.Any], T.List[T.Any]]:  #106 (line in Coconut source)
        """A run of the same kind of differences, as one."""  #106 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    @_coconut_match_params('0 run', {"run": 'T.List[T.Any]', "return": 'PolyDiff[T.List[T.Any], T.List[T.Any]]'})  #106 (line in Coconut source)
    def _grouped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """A run of the same kind of differences, as one."""  #106 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #106 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #109 (line in Coconut source)
                run = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #109 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) >= 1):  #109 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9[0]  #109 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_9  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, First):  #109 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is First and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, First, 'First', 1)  #109 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #109 (line in Coconut source)
                            if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                run = _coconut_match_set_name_run  #109 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #109 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _grouped:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)

                return First([d.first for d in run])  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #110 (line in Coconut source)
                run = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #110 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) >= 1):  #110 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12[0]  #110 (line in Coconut source)
                    _coconut_match_set_name_run = _coconut_match_temp_12  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Second):  #110 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Second and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, Second, 'Second', 1)  #110 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                run = _coconut_match_set_name_run  #110 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #110 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _grouped:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)

                return Second([d.second for d in run])  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #111 (line in Coconut source)
                run = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #111 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_15  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_match_check_1:  #111 (line in Coconut source)
                run = _coconut_match_set_name_run  #111 (line in Coconut source)

                return Both([d.first for d in run], [d.second for d in run])  #111 (line in Coconut source)



        if _coconut_match_check_1 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _grouped:', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #114 (line in Coconut source)

def getGroupedDiffBy(eq: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_2], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_4], ys: _coconut.typing.Iterable[_coconut_typevar_B_2]) -> T.List[PolyDiff[T.List[_coconut_typevar_A_4], T.List[_coconut_typevar_B_2]]]:  #114 (line in Coconut source)
    """
    getGroupedDiffBy :: (a -> b -> Bool) -> [a] -> [b] -> [PolyDiff [a] [b]]
    """  #117 (line in Coconut source)
    return [_grouped(list(run)) for _, run in _groupby(getDiffBy(eq, xs, ys), type)]  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getGroupedDiffBy)  #114 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def getGroupedDiff(xs: _coconut.typing.Iterable[_coconut_typevar_A_5], ys: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> T.List[Diff[T.List[_coconut_typevar_A_5]]]:  #121 (line in Coconut source)
    """
    getGroupedDiff :: Eq a => [a] -> [a] -> [Diff [a]]
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(getGroupedDiffBy)((_coconut.operator.eq), xs, ys)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getGroupedDiff)  #121 (line in Coconut source)


__all__ = [  #128 (line in Coconut source)
    "Diff",  #129 (line in Coconut source)
    "PolyDiff",  #130 (line in Coconut source)
    "First",  #131 (line in Coconut source)
    "Second",  #132 (line in Coconut source)
    "Both",  #133 (line in Coconut source)
    "getDiff",  #134 (line in Coconut source)
    "getDiffBy",  #135 (line in Coconut source)
    "getGroupedDiff",  #136 (line in Coconut source)
    "getGroupedDiffBy"]  #137 (line in Coconut source)

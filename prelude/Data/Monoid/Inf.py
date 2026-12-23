#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x481dc676

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Data/Monoid/Inf.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Monoid.Inf (the monoid-extras package): values with an infinity, which
makes a monoid of the least of them, or the greatest.

    minimum([3, 1, 2]) == PosFinite(1)
    minimum([]) == PosInfinity()
    PosFinite(3) <> PosFinite(1) <> PosInfinity() == PosFinite(1)

Haskell's Inf has a parameter that says which infinity it has, which isn't
known here when the program runs, so each has a type of its own.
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

from prelude.util import deriving  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_PosInf: 'PosInf[_coconut.typing.Any]'  #18 (line in Coconut source)
class _coconut_union_PosInf(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
    """
    type PosInf = Inf Pos
    data PosInf a = PosFinite a | PosInfinity
    -- with an infinity that's greater than everything; <> is the least
    """  #23 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_PosInf[_coconut.typing.Any]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PosInf[_coconut.typing.Any]]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('PosFinite', 'PosInfinity')  #18 (line in Coconut source)

    def __mappend__(self: _coconut.typing.Union[PosFinite[_coconut_typevar_A_0], PosInfinity[_coconut_typevar_A_0]], other: PosInf[_coconut_typevar_A_0]) -> PosInf[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  # type: ignore[operator]  #27 (line in Coconut source)
        return self if self <= other else other  # type: ignore[operator]  #27 (line in Coconut source)


    @staticmethod  #29 (line in Coconut source)
    def __mempty__() -> PosInf[T.Any]:  #30 (line in Coconut source)
        return PosInfinity()  #30 (line in Coconut source)


    @staticmethod  #32 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> PosInf[_coconut_typevar_B_0]:  #33 (line in Coconut source)
        return PosFinite(x)  #33 (line in Coconut source)


    if TYPE_CHECKING:  #35 (line in Coconut source)
        @_coconut_tco  #35 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[PosFinite[_coconut_typevar_A_0], PosInfinity[_coconut_typevar_A_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        @_coconut_tco  #35 (line in Coconut source)
        @_coconut_match_params('0 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #36 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #35 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #35 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #35 (line in Coconut source)
            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
                if TYPE_CHECKING:  #37 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #37 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #37 (line in Coconut source)
                    x = _coconut_sentinel  #37 (line in Coconut source)
                    func = _coconut_sentinel  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #37 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, PosFinite):  #37 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is PosFinite and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, PosFinite, 'PosFinite', 1)  #37 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #37 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #37 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    x = _coconut_match_set_name_x  #37 (line in Coconut source)
                    func = _coconut_match_set_name_func  #37 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
                if TYPE_CHECKING:  #38 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #38 (line in Coconut source)
                    self = _coconut_sentinel  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #38 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    self = _coconut_match_set_name_self  #38 (line in Coconut source)

                    return self  #38 (line in Coconut source)



            if _coconut_match_check_0 is False:  #35 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__:', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #18 (line in Coconut source)
_coconut.class_named(_coconut_py_str('PosInf'))(_coconut_union_PosInf)  #18 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_PosFinite(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('value',)  #24 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_PosFinite(_coconut.typing.NamedTuple("PosFinite", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class PosFinite(_coconut_union_PosInf[_coconut_typevar_A_0], _coconut_data_fields_PosFinite[_coconut_typevar_A_0], _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('value',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        value: _coconut_typevar_A_0  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #24 (line in Coconut source)
class PosInfinity(_coconut_union_PosInf[_coconut_typevar_A_0], _coconut.collections.namedtuple("PosInfinity", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

if TYPE_CHECKING:  #18 (line in Coconut source)
    PosInf = _coconut.typing.Union[PosFinite[_coconut_typevar_A_0], PosInfinity[_coconut_typevar_A_0]]  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_PosInf.__union_variants__ = (PosFinite, PosInfinity)  #18 (line in Coconut source)
    _coconut_union_PosInf.__union__ = _coconut_union_PosInf  #18 (line in Coconut source)
    PosInf = _coconut_union_PosInf  #18 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #56 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_NegInf: 'NegInf[_coconut.typing.Any]'  #41 (line in Coconut source)
class _coconut_union_NegInf(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #41 (line in Coconut source)
    """
    type NegInf = Inf Neg
    data NegInf a = NegInfinity | NegFinite a
    -- with an infinity that's less than everything; <> is the greatest
    """  #46 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_NegInf[_coconut.typing.Any]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NegInf[_coconut.typing.Any]]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('NegInfinity', 'NegFinite')  #41 (line in Coconut source)

    def __mappend__(self: _coconut.typing.Union[NegInfinity[_coconut_typevar_A_1], NegFinite[_coconut_typevar_A_1]], other: NegInf[_coconut_typevar_A_1]) -> NegInf[_coconut_typevar_A_1]:  # pyright: ignore[reportGeneralTypeIssues]  # type: ignore[operator]  #50 (line in Coconut source)
        return self if self >= other else other  # type: ignore[operator]  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    def __mempty__() -> NegInf[T.Any]:  #53 (line in Coconut source)
        return NegInfinity()  #53 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> NegInf[_coconut_typevar_B_1]:  #56 (line in Coconut source)
        return NegFinite(x)  #56 (line in Coconut source)


    if TYPE_CHECKING:  #58 (line in Coconut source)
        @_coconut_tco  #58 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[NegInfinity[_coconut_typevar_A_1], NegFinite[_coconut_typevar_A_1]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #58 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        @_coconut_tco  #58 (line in Coconut source)
        @_coconut_match_params('0 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #59 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #58 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #58 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #58 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #58 (line in Coconut source)
            if not _coconut_match_check_1:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
                if TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #60 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #60 (line in Coconut source)
                    x = _coconut_sentinel  #60 (line in Coconut source)
                    func = _coconut_sentinel  #60 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #60 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #60 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, NegFinite):  #60 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is NegFinite and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, NegFinite, 'NegFinite', 1)  #60 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_4  #60 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #60 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #60 (line in Coconut source)
                            if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                _coconut_match_check_1 = True  #60 (line in Coconut source)
                if _coconut_match_check_1:  #60 (line in Coconut source)
                    x = _coconut_match_set_name_x  #60 (line in Coconut source)
                    func = _coconut_match_set_name_func  #60 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #60 (line in Coconut source)

            if not _coconut_match_check_1:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
                if TYPE_CHECKING:  #61 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #61 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #61 (line in Coconut source)
                    self = _coconut_sentinel  #61 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #61 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_1 = True  #61 (line in Coconut source)
                if _coconut_match_check_1:  #61 (line in Coconut source)
                    self = _coconut_match_set_name_self  #61 (line in Coconut source)

                    return self  #61 (line in Coconut source)



            if _coconut_match_check_1 is False:  #58 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__:', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)
_coconut.class_named(_coconut_py_str('NegInf'))(_coconut_union_NegInf)  #41 (line in Coconut source)
class NegInfinity(_coconut_union_NegInf[_coconut_typevar_A_1], _coconut.collections.namedtuple("NegInfinity", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    class _coconut_data_fields_NegFinite(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #48 (line in Coconut source)
        __match_args__ = ('value',)  #48 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_1'):  #48 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_1':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    class _coconut_data_fields_NegFinite(_coconut.typing.NamedTuple("NegFinite", [("value", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #48 (line in Coconut source)
        __slots__ = ()  #48 (line in Coconut source)
class NegFinite(_coconut_union_NegInf[_coconut_typevar_A_1], _coconut_data_fields_NegFinite[_coconut_typevar_A_1], _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('value',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        value: _coconut_typevar_A_1  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #48 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    NegInf = _coconut.typing.Union[NegInfinity[_coconut_typevar_A_1], NegFinite[_coconut_typevar_A_1]]  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_NegInf.__union_variants__ = (NegInfinity, NegFinite)  #41 (line in Coconut source)
    _coconut_union_NegInf.__union__ = _coconut_union_NegInf  #41 (line in Coconut source)
    NegInf = _coconut_union_NegInf  #41 (line in Coconut source)

deriving("Ord", "Read", "Functor", "Foldable", "Traversable")(PosInf)  #64 (line in Coconut source)
deriving("Ord", "Read", "Functor", "Foldable", "Traversable")(NegInf)  #65 (line in Coconut source)

#: posInfty :: PosInf a
posInfty: PosInf[T.Any] = PosInfinity()  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
#: negInfty :: NegInf a
negInfty: NegInf[T.Any] = NegInfinity()  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #73 (line in Coconut source)

def posFinite(x: _coconut_typevar_A_2) -> PosInf[_coconut_typevar_A_2]:  #73 (line in Coconut source)
    """
    posFinite :: a -> PosInf a
    """  #76 (line in Coconut source)
    return PosFinite(x)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(posFinite)  #73 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #80 (line in Coconut source)

def negFinite(x: _coconut_typevar_A_3) -> NegInf[_coconut_typevar_A_3]:  #80 (line in Coconut source)
    """
    negFinite :: a -> NegInf a
    """  #83 (line in Coconut source)
    return NegFinite(x)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(negFinite)  #80 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #87 (line in Coconut source)

def minimum(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> PosInf[_coconut_typevar_A_4]:  #87 (line in Coconut source)
    """
    minimum :: Ord a => [a] -> PosInf a
    -- infinity, if there aren't any
    """  #91 (line in Coconut source)
    return min((PosFinite(x) for x in xs), default=posInfty)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #87 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #95 (line in Coconut source)

def maximum(xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> NegInf[_coconut_typevar_A_5]:  #95 (line in Coconut source)
    """
    maximum :: Ord a => [a] -> NegInf a
    """  #98 (line in Coconut source)
    return max((NegFinite(x) for x in xs), default=negInfty)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #95 (line in Coconut source)


__all__ = [  #102 (line in Coconut source)
    "PosInf",  #103 (line in Coconut source)
    "PosFinite",  #104 (line in Coconut source)
    "PosInfinity",  #105 (line in Coconut source)
    "NegInf",  #106 (line in Coconut source)
    "NegFinite",  #107 (line in Coconut source)
    "NegInfinity",  #108 (line in Coconut source)
    "posInfty",  #109 (line in Coconut source)
    "negInfty",  #110 (line in Coconut source)
    "posFinite",  #111 (line in Coconut source)
    "negFinite",  #112 (line in Coconut source)
    "minimum",  #113 (line in Coconut source)
    "maximum"]  #114 (line in Coconut source)

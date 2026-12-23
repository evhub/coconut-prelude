#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbed9c6bd

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/Data/Biapplicative.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Biapplicative (the bifunctors package): Bifunctors that can be combined,
like Applicatives with two results.

    (str.upper, (.+1)) <<*>> ("a", 1) == ("A", 2)
    traverseBia(n => divmod(n, 10), [12, 34]) == ([1, 3], [2, 4])

Instances: tuples of two or more components (whose first ones must be
Monoids), Const, Tagged, the types of Data.Bifunctor's modules, and any type
with the methods __biliftA2__(self, f, g, other) and __bipure__(a, b) (static).
bipure(a, b) is a placeholder until it's combined with one of these.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.classes import Polymorphic  #16 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #16 (line in Coconut source)
from prelude.base.classes import asTypeOf  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import mempty  #16 (line in Coconut source)
from prelude.base.foldable import traverse  #17 (line in Coconut source)
from prelude.base.instances import defines  #18 (line in Coconut source)
from prelude.base.instances import method  #18 (line in Coconut source)
from prelude.base.instances import noInstance  #18 (line in Coconut source)
from prelude.Data.Tagged import Tagged  #19 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #20 (line in Coconut source)
from prelude.Control.Monad.State import state  #20 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Bifunctor import first  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Bifunctor import second  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #22 (line in Coconut source)


class BiPure(_coconut.collections.namedtuple("BiPure", ('a', 'b')), Polymorphic):  #25 (line in Coconut source)
    """bipure(a, b) before it knows what Biapplicative it's in."""  #26 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('a', 'b')  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (a, b,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    @_coconut_tco  #28 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #28 (line in Coconut source)
        return _coconut_tail_call_of(_bipure_like)(example, self.a, self.b)  #28 (line in Coconut source)


    def __bimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> BiPure:  #30 (line in Coconut source)
        return BiPure(f(self.a), g(self.b))  #30 (line in Coconut source)


    def __biliftA2__(self, f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any], other: BiPure) -> BiPure:  #32 (line in Coconut source)
        return BiPure(f(self.a, other.a), g(self.b, other.b))  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'b'))  #33 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _bipure_like(example: T.Any, a: T.Any, b: T.Any) -> T.Any:  #36 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('0 example, a, b', {"example": 'T.Any', "a": 'T.Any', "b": 'T.Any', "return": 'T.Any'})  #37 (line in Coconut source)
    def _bipure_like(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        if TYPE_CHECKING:  #36 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #36 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #38 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #38 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #38 (line in Coconut source)
                example = _coconut_sentinel  #38 (line in Coconut source)
                a = _coconut_sentinel  #38 (line in Coconut source)
                b = _coconut_sentinel  #38 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #38 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #38 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #38 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_1  #38 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_2  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                example = _coconut_match_set_name_example  #38 (line in Coconut source)
                a = _coconut_match_set_name_a  #38 (line in Coconut source)
                b = _coconut_match_set_name_b  #38 (line in Coconut source)
                if (defines)(example, "__bipure__"):  #38 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__bipure__"))(a, b)  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #39 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #39 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #39 (line in Coconut source)
                example = _coconut_sentinel  #39 (line in Coconut source)
                a = _coconut_sentinel  #39 (line in Coconut source)
                b = _coconut_sentinel  #39 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #39 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #39 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #39 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_3  #39 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_4  #39 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_5  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                example = _coconut_match_set_name_example  #39 (line in Coconut source)
                a = _coconut_match_set_name_a  #39 (line in Coconut source)
                b = _coconut_match_set_name_b  #39 (line in Coconut source)
                if _is_plain_tuple(example):  #39 (line in Coconut source)

                    return (*([mempty,] * (len(example) - 2)), a, b)  #39 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #40 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #40 (line in Coconut source)
                example = _coconut_sentinel  #40 (line in Coconut source)
                a = _coconut_sentinel  #40 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("example" not in _coconut_match_kwargs) and ("a" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Const):  #40 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_args[0]  #40 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[1]  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                example = _coconut_match_set_name_example  #40 (line in Coconut source)
                a = _coconut_match_set_name_a  #40 (line in Coconut source)

                return _coconut_tail_call_of(Const)(a)  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #41 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #41 (line in Coconut source)
                example = _coconut_sentinel  #41 (line in Coconut source)
                b = _coconut_sentinel  #41 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("example" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Tagged):  #41 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #41 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_6  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                example = _coconut_match_set_name_example  #41 (line in Coconut source)
                b = _coconut_match_set_name_b  #41 (line in Coconut source)

                return _coconut_tail_call_of(Tagged)(b)  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
            if TYPE_CHECKING:  #42 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #42 (line in Coconut source)
                example = _coconut_sentinel  #42 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("example" not in _coconut_match_kwargs):  #42 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_args[0]  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                example = _coconut_match_set_name_example  #42 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Biapplicative", example)  #42 (line in Coconut source)



        if _coconut_match_check_0 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bipure_like:', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




def bipure(a: T.Any, b: T.Any) -> T.Any:  #45 (line in Coconut source)
    """
    bipure :: Biapplicative p => a -> b -> p a b
    """  #48 (line in Coconut source)
    return BiPure(a, b)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bipure)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def biliftA2(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #52 (line in Coconut source)
    """
    biliftA2 :: Biapplicative p => (a -> b -> c) -> (d -> e -> f) -> p a d -> p b e -> p c f
    -- biliftA2((+), max, (1, 2), (3, 4)) == (4, 4)
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(_biliftA2)(f, g, (asTypeOf)(x, y), (asTypeOf)(y, x))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biliftA2)  #52 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def _biliftA2(f: _coconut.typing.Callable[[T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #60 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('0 f, g, x, y', {"f": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "g": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #61 (line in Coconut source)
    def _biliftA2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #60 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #60 (line in Coconut source)
        if not _coconut_match_check_1:  #62 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #62 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #62 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #62 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #62 (line in Coconut source)
                f = _coconut_sentinel  #62 (line in Coconut source)
                g = _coconut_sentinel  #62 (line in Coconut source)
                x = _coconut_sentinel  #62 (line in Coconut source)
                y = _coconut_sentinel  #62 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("y" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #62 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #62 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #62 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("y")  #62 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_7  #62 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_8  #62 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #62 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_10  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                f = _coconut_match_set_name_f  #62 (line in Coconut source)
                g = _coconut_match_set_name_g  #62 (line in Coconut source)
                x = _coconut_match_set_name_x  #62 (line in Coconut source)
                y = _coconut_match_set_name_y  #62 (line in Coconut source)
                if (defines)(x, "__biliftA2__"):  #62 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__biliftA2__"))(f, g, y)  #62 (line in Coconut source)
                else:  #62 (line in Coconut source)
                    _coconut_match_check_1 = False  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_init = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_sentinel  #63 (line in Coconut source)
                f = _coconut_sentinel  #63 (line in Coconut source)
                g = _coconut_sentinel  #63 (line in Coconut source)
                x = _coconut_sentinel  #63 (line in Coconut source)
                a = _coconut_sentinel  #63 (line in Coconut source)
                b = _coconut_sentinel  #63 (line in Coconut source)
                init = _coconut_sentinel  #63 (line in Coconut source)
                c = _coconut_sentinel  #63 (line in Coconut source)
                d = _coconut_sentinel  #63 (line in Coconut source)
                other = _coconut_sentinel  #63 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("f" not in _coconut_match_kwargs) and ("g" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs):  #63 (line in Coconut source)
                if ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Iterable))) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list)) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Iterable))):  #63 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[0]  #63 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_args[1]  #63 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[2]  #63 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut.list(_coconut_match_args[2])  #63 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut.list(_coconut_match_args[3])  #63 (line in Coconut source)
                    if (_coconut.len(_coconut_match_temp_11) >= 2) and (_coconut.len(_coconut_match_temp_12) >= 2):  #63 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[-2]  #63 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_11[-1]  #63 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_12[-2]  #63 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_12[-1]  #63 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11[:-2]  #63 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12[:-2]  #63 (line in Coconut source)
                        _coconut_match_set_name_init = _coconut_match_temp_13  #63 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_14  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                f = _coconut_match_set_name_f  #63 (line in Coconut source)
                g = _coconut_match_set_name_g  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)
                a = _coconut_match_set_name_a  #63 (line in Coconut source)
                b = _coconut_match_set_name_b  #63 (line in Coconut source)
                init = _coconut_match_set_name_init  #63 (line in Coconut source)
                c = _coconut_match_set_name_c  #63 (line in Coconut source)
                d = _coconut_match_set_name_d  #63 (line in Coconut source)
                other = _coconut_match_set_name_other  #63 (line in Coconut source)
                if _is_plain_tuple(x):  #63 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[2], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[3], _coconut.str_like_types))):  #63 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _biliftA2:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)

                    return (*map(mappend, init, other), f(a, c), g(b, d))  #64 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut_match_check_1 = False  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #65 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #65 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #65 (line in Coconut source)
                f = _coconut_sentinel  #65 (line in Coconut source)
                a = _coconut_sentinel  #65 (line in Coconut source)
                c = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("f" not in _coconut_match_kwargs):  #65 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #65 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #65 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3]  #65 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_15, Const)) and (_coconut.isinstance(_coconut_match_temp_16, Const)):  #65 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Const, 'Const', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Const, 'Const', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    if (_coconut_match_temp_17 is not None) and (_coconut_match_temp_18 is not None):  #65 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_17[0]  #65 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_18[0]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                f = _coconut_match_set_name_f  #65 (line in Coconut source)
                a = _coconut_match_set_name_a  #65 (line in Coconut source)
                c = _coconut_match_set_name_c  #65 (line in Coconut source)

                return _coconut_tail_call_of(Const)(f(a, c))  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #66 (line in Coconut source)
                g = _coconut_sentinel  #66 (line in Coconut source)
                b = _coconut_sentinel  #66 (line in Coconut source)
                d = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("g" not in _coconut_match_kwargs):  #66 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[1]  #66 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #66 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[3]  #66 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_19, Tagged)) and (_coconut.isinstance(_coconut_match_temp_20, Tagged)):  #66 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Tagged, 'Tagged', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, Tagged, 'Tagged', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                    if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #66 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_21[0]  #66 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_22[0]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                g = _coconut_match_set_name_g  #66 (line in Coconut source)
                b = _coconut_match_set_name_b  #66 (line in Coconut source)
                d = _coconut_match_set_name_d  #66 (line in Coconut source)

                return _coconut_tail_call_of(Tagged)(g(b, d))  #66 (line in Coconut source)

        if not _coconut_match_check_1:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #67 (line in Coconut source)
                x = _coconut_sentinel  #67 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #67 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[2]  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                x = _coconut_match_set_name_x  #67 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Biapplicative", x)  #67 (line in Coconut source)



        if _coconut_match_check_1 is False:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _biliftA2:', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)




@_coconut_tco  #70 (line in Coconut source)
def biap(fs: T.Any, xs: T.Any) -> T.Any:  #70 (line in Coconut source)
    """
    (<<*>>) :: Biapplicative p => p (a -> b) (c -> d) -> p a c -> p b d
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(biliftA2)((_coconut_back_pipe), (_coconut_back_pipe), fs, xs)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biap)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def biapFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #77 (line in Coconut source)
    """
    (<<**>>) :: Biapplicative p => p a c -> p (a -> b) (c -> d) -> p b d
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(biliftA2)((_coconut_pipe), (_coconut_pipe), xs, fs)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biapFlipped)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def biapRight(x: T.Any, y: T.Any) -> T.Any:  #84 (line in Coconut source)
    """
    (*>>) :: Biapplicative p => p a b -> p c d -> p c d
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(biliftA2)(lambda _, b: b, lambda _, b: b, x, y)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biapRight)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def biapLeft(x: T.Any, y: T.Any) -> T.Any:  #91 (line in Coconut source)
    """
    (<<*) :: Biapplicative p => p a b -> p c d -> p a b
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(biliftA2)(lambda a, _: a, lambda a, _: a, x, y)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biapLeft)  #91 (line in Coconut source)


_coconut_op_U3c_U3c_U24_U3e_U3e = (_coconut_back_pipe)  #103 (line in Coconut source)
_coconut_op_U3c_U3c_U2a_U3e_U3e = biap  #104 (line in Coconut source)
_coconut_op_U3c_U3c_U2a_U2a_U3e_U3e = biapFlipped  #105 (line in Coconut source)
_coconut_op_U2a_U3e_U3e = biapRight  #106 (line in Coconut source)
_coconut_op_U3c_U3c_U2a = biapLeft  #107 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def biliftA3(  #110 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], g: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], x: T.Any, y: T.Any, z: T.Any  #111 (line in Coconut source)
    ) -> T.Any:  #112 (line in Coconut source)
    """
    biliftA3 :: Biapplicative w => (a -> b -> c -> d) -> (e -> f -> g -> h) -> w a e -> w b f -> w c g -> w d h
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(biap)(biliftA2((lambda a, b: _coconut_partial(f, a, b)), lambda a, b: _coconut_partial(g, a, b), x, y), z)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biliftA3)  #110 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def traverseBia(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #119 (line in Coconut source)
    """
    traverseBia :: (Traversable t, Biapplicative p) => (a -> p b c) -> t a -> p (t b) (t c)
    -- traverseBia(n => divmod(n, 10), [12, 34]) == ([1, 3], [2, 4])
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(traverseBiaWith)((lambda f: _coconut_partial(traverse, f)), func, xs)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseBia)  #119 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def sequenceBia(xs: T.Any) -> T.Any:  #127 (line in Coconut source)
    """
    sequenceBia :: (Traversable t, Biapplicative p) => t (p b c) -> p (t b) (t c)
    -- sequenceBia([(1, "a"), (2, "b")]) == ([1, 2], ["a", "b"])
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(traverseBia)(ident, xs)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceBia)  #127 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    _Traversal = _coconut.TypeAliasType("_Traversal", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]')  # type: _coconut.typing.TypeAlias  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    _Traversal = _coconut_type_alias('_Traversal', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]', _coconut.globals())  #135 (line in Coconut source)



@_coconut_tco  #138 (line in Coconut source)
def traverseBiaWith(trav: _Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #138 (line in Coconut source)
    """
    traverseBiaWith :: Biapplicative p => (forall f x. Applicative f => (a -> f x) -> s -> f (t x)) -> (a -> p b c) -> s -> p (t b) (t c)
    -- traverseBia for a traversal
    """  #142 (line in Coconut source)
    targets = ((asTypeOf)(trav(lambda x: Const([x,]))(s), Const([]))).getConst  #143 (line in Coconut source)
    both = (  #144 (line in Coconut source)
        (_coconut_complex_partial(reduce, {0: _coconut_lambda_partial(biliftA2, lambda xs, x: (*xs, x), lambda xs, x: (*xs, x)), 2: bipure((), ())}, 3, ()))(  #147 (line in Coconut source)
        (map)(func, targets)))  #146 (line in Coconut source)
    return _coconut_tail_call_of(bimap)(_coconut_partial(_refill, trav, s), _coconut_partial(_refill, trav, s), both)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseBiaWith)  #138 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _refill(trav: _Traversal, s: T.Any, xs: _coconut.typing.Sequence[T.Any]) -> T.Any:  #152 (line in Coconut source)
    """s with these values at the traversal's targets."""  #153 (line in Coconut source)
    return _coconut_tail_call_of(evalState)(trav(lambda _: state(lambda i: (xs[i], i + 1)))(s), 0)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refill)  #152 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "bipure",  #158 (line in Coconut source)
    "biliftA2",  #159 (line in Coconut source)
    "biliftA3",  #160 (line in Coconut source)
    "biap",  #161 (line in Coconut source)
    "biapFlipped",  #162 (line in Coconut source)
    "biapRight",  #163 (line in Coconut source)
    "biapLeft", "_coconut_op_U3c_U3c_U24_U3e_U3e", "_coconut_op_U3c_U3c_U2a_U3e_U3e", "_coconut_op_U3c_U3c_U2a_U2a_U3e_U3e", "_coconut_op_U2a_U3e_U3e", "_coconut_op_U3c_U3c_U2a",  #164 (line in Coconut source)
    "traverseBia",  #170 (line in Coconut source)
    "sequenceBia",  #171 (line in Coconut source)
    "traverseBiaWith",  #172 (line in Coconut source)
    "bimap",  #173 (line in Coconut source)
    "first",  #174 (line in Coconut source)
    "second"]  #175 (line in Coconut source)

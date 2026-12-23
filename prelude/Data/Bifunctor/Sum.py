#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd3844a29

# Compiled with Coconut version 3.4.0-post_dev24
# This file was compiled from ../../../prelude-source/Data/Bifunctor/Sum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Bifunctor.Sum (the bifunctors package): one of two Bifunctors.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev24', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #8 (line in Coconut source)
from prelude.Data.Bifunctor.Internal import Bifunctorial  #9 (line in Coconut source)
from prelude.Data.Bifoldable import _bitoList  #10 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #11 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Within  #12 (line in Coconut source)


class _coconut_union_Sum(_coconut.union_base):  #15 (line in Coconut source)
    """
    data Sum p q a b = L2 (p a b) | R2 (q a b)
    """  #18 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[L2], _coconut.typing.Type[R2]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Sum]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('L2', 'R2')  #15 (line in Coconut source)

    @_coconut_tco  #23 (line in Coconut source)
    def __bimap__(self: Sum, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Sum:  # pyright: ignore[reportGeneralTypeIssues]  #23 (line in Coconut source)
        return _coconut_tail_call_of(_again)(self, bimap(f, g, _inner(self)))  #23 (line in Coconut source)


    @_coconut_tco  #25 (line in Coconut source)
    def __bitoList__(self: Sum) -> _coconut.typing.Iterable[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #25 (line in Coconut source)
        return _coconut_tail_call_of(_bitoList)(_inner(self))  #25 (line in Coconut source)


    @_coconut_tco  #27 (line in Coconut source)
    def __bitraverse__(self: Sum, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(_again, self), bitraverse(f, g, _inner(self)))  #28 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __within__(self: Sum, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Sum:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)
        return _coconut_tail_call_of(_again)(self, func(_inner(self)))  #30 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __bifmap__(self: Sum, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Sum:  # pyright: ignore[reportGeneralTypeIssues]  #32 (line in Coconut source)
        return _coconut_tail_call_of(self.__bibind__)(_coconut_base_compose(nat, ((lambda x: R2(x)), 0, False)))  #32 (line in Coconut source)


    @staticmethod  #34 (line in Coconut source)
    def __bireturn__(p: T.Any) -> Sum:  #35 (line in Coconut source)
        return R2(p)  #35 (line in Coconut source)


    if TYPE_CHECKING:  #37 (line in Coconut source)
        @_coconut_tco  #37 (line in Coconut source)
        def __bibind__(self: Sum, func: _coconut.typing.Callable[[T.Any], Sum]) -> Sum:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #37 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: Sum, func: _coconut.typing.Callable[[T.Any], Sum]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)
            if _coconut.isinstance(self, _coconut.unhandled_data_type(L2, 1)[0] or L2) or _coconut.isinstance(self, _coconut.unhandled_data_type(R2, 1)[0] or R2):  #37 (line in Coconut source)
                pass  #37 (line in Coconut source)
            else:  #37 (line in Coconut source)
                _coconut.match_must_be_total(self)  #37 (line in Coconut source)

    else:  #37 (line in Coconut source)
        @_coconut_tco  #37 (line in Coconut source)
        @_coconut_match_params('0 self, func', {"func": '_coconut.typing.Callable[[T.Any], Sum]', "return": 'Sum'}, classdict=_coconut.locals())  #38 (line in Coconut source)
        def __bibind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #37 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #37 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
            if not _coconut_match_check_0:  #39 (line in Coconut source)
                if TYPE_CHECKING:  #39 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #39 (line in Coconut source)
                    self = _coconut_sentinel  #39 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #39 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, L2):  #39 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, L2, 'L2', 1)  # type: _coconut.matched_fields  #39 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    self = _coconut_match_set_name_self  #39 (line in Coconut source)

                    return self  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                if TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_sentinel  #40 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #40 (line in Coconut source)
                    q = _coconut_sentinel  #40 (line in Coconut source)
                    func = _coconut_sentinel  #40 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #40 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, R2):  #40 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, R2, 'R2', 1)  # type: _coconut.matched_fields  #40 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_3  #40 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #40 (line in Coconut source)
                            _coconut_match_set_name_q = _coconut_match_temp_4[0]  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    q = _coconut_match_set_name_q  #40 (line in Coconut source)
                    func = _coconut_match_set_name_func  #40 (line in Coconut source)

                    return _coconut_tail_call_of(func)(q)  #40 (line in Coconut source)



            if _coconut_match_check_0 is False:  #37 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bibind__:', _coconut_match_args)  #37 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #15 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Sum'))(_coconut_union_Sum)  #15 (line in Coconut source)
class L2(_coconut_union_Sum, _coconut.collections.namedtuple("L2", ('x',)), Within, Bifunctorial, _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('x',)  #19 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class R2(_coconut_union_Sum, _coconut.collections.namedtuple("R2", ('x',)), Within, Bifunctorial, _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('x',)  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    Sum = L2 | R2  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_Sum.__union_variants__ = (L2, R2)  #15 (line in Coconut source)
    _coconut_union_Sum.__union__ = _coconut_union_Sum  #15 (line in Coconut source)
    Sum = _coconut_union_Sum  #15 (line in Coconut source)

def _inner(s: T.Any) -> T.Any:  #43 (line in Coconut source)
    return s.x  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inner)  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _again(s: T.Any, x: T.Any) -> Sum:  #46 (line in Coconut source)
    return _coconut_tail_call_of(type(s))(x)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_again)  #46 (line in Coconut source)


__all__ = ["Sum", "L2", "R2"]  #49 (line in Coconut source)

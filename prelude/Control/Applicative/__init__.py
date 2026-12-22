#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3c117135

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../../prelude-source/Control/Applicative/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Applicative: the Applicative and Alternative classes, and ZipList.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from collections.abc import Sized as _Sized  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.classes import fmap  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import fmapConst  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import pure  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import ap  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import liftA  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import liftA2  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import liftA3  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import seqAr  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import seqAl  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import apFlipped  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import empty  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import alt  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import optional  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.foldable import asum  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.base.types import Nothing  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.base.types import NonTermination  #25 (line in Coconut source)
from prelude.base.newtype import Wrapper  #26 (line in Coconut source)
from prelude.Data.Functor.Const import Const  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Data.Functor.Const import getConst  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  # NOQA (re-exported)  #28 (line in Coconut source)


class ZipList(_coconut.typing.NamedTuple("ZipList", [("getZipList", '_coconut.typing.Iterable[T.Any]')]), Wrapper):  #31 (line in Coconut source)
    """
    newtype ZipList a = ZipList {getZipList :: [a]}
    -- the Applicative that zips rather than taking all combinations; e.g.
    --  ZipList([f, g]) <*> ZipList([x, y]) == ZipList([f(x), g(y)]), and
    --  pure(x) is the infinite ZipList(repeat(x))
    """  #37 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('getZipList',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipList,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

    @_coconut_tco  #38 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> ZipList:  #38 (line in Coconut source)
        return _coconut_tail_call_of(ZipList)(_to_list_if_sized(self.getZipList, map(func, self.getZipList)))  #38 (line in Coconut source)


    @classmethod  #42 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> ZipList:  #43 (line in Coconut source)
        return _coconut_tail_call_of(ZipList)(cycle((x,)))  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __ap__(self, other: ZipList) -> ZipList:  #45 (line in Coconut source)
        return _coconut_tail_call_of(ZipList)(_to_list_if_sized(self.getZipList if (isinstance)(self.getZipList, _Sized) else other.getZipList, map(lambda f, x: f(x), self.getZipList, other.getZipList)))  #46 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __mappend__(self, other: ZipList) -> ZipList:  #53 (line in Coconut source)
        from prelude.base.classes import mappend  #54 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #55 (line in Coconut source)


    def __alt__(self, other: ZipList) -> ZipList:  #57 (line in Coconut source)
        _coconut_where_xs_0 = list(self.getZipList)  #58 (line in Coconut source)

        return ZipList(_coconut_where_xs_0 + list(_coconut_iter_getitem(other.getZipList, _coconut.slice(len(_coconut_where_xs_0), None))))  #57 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def __empty__() -> ZipList:  #61 (line in Coconut source)
        return _coconut_tail_call_of(ZipList)([])  #61 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #63 (line in Coconut source)
        return self.getZipList  #63 (line in Coconut source)


    def __traverse__(self, func: T.Any) -> T.Any:  #65 (line in Coconut source)
        from prelude.base.foldable import traverse  #66 (line in Coconut source)
        return fmap(ZipList, traverse(func, list(self.getZipList)))  #67 (line in Coconut source)



def _to_list_if_sized(example: _coconut.typing.Iterable[T.Any], items: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #70 (line in Coconut source)
    return list(items) if (isinstance)(example, _Sized) else items  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_list_if_sized)  #70 (line in Coconut source)


getZipList = ((lambda _coconut_obj: _coconut_obj.getZipList) if TYPE_CHECKING else _coconut.operator.attrgetter("getZipList"))  #74 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def some(v: T.Any) -> T.Any:  #77 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (ReadP and Parsec
    --  parsers have one, as many1); Nothing and empty lists give
    --  themselves, and anything else would never finish (as in Haskell,
    --  where only a lazy type gets an answer) and raises NonTermination
    """  #77 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    @_coconut_mark_as_match  #84 (line in Coconut source)
    def some(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (ReadP and Parsec
    --  parsers have one, as many1); Nothing and empty lists give
    --  themselves, and anything else would never finish (as in Haskell,
    --  where only a lazy type gets an answer) and raises NonTermination
    """  #77 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #77 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #77 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #77 (line in Coconut source)
        if TYPE_CHECKING:  #77 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #77 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #77 (line in Coconut source)
        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #86 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                v = _coconut_sentinel  #86 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #86 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_0  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #86 (line in Coconut source)
                    v = _coconut_match_set_name_v  #86 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(v, "__some__")):  #86 (line in Coconut source)
                _coconut_match_check_0 = False  #86 (line in Coconut source)

            if _coconut_match_check_0:  #86 (line in Coconut source)

                    if TYPE_CHECKING:  #86 (line in Coconut source)
                        assert (defines)(v, "__some__")  #86 (line in Coconut source)
                    return _coconut_tail_call_of(method(v, "__some__"))()  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
                if TYPE_CHECKING:  #87 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_sentinel  #87 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_sentinel  #87 (line in Coconut source)
                    _coconut_match_temp_3 = False  # type: _coconut.bool  #87 (line in Coconut source)
                if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_4 = Nothing  #87 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, _coconut_match_temp_4)):  #87 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_4, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_4)  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    _coconut_match_check_0 = False  #87 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #87 (line in Coconut source)
                        if _coconut_match_temp_2:  #87 (line in Coconut source)
                            _coconut_match_temp_5 = (_coconut_tuple_len(_coconut_match_temp_1) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_1) <= _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_1, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_1, i) == _coconut.getattr(_coconut_match_temp_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_1, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_1) == 0  #87 (line in Coconut source)
                            if _coconut_match_temp_5:  #87 (line in Coconut source)
                                _coconut_match_check_0 = True  #87 (line in Coconut source)

                    if not _coconut_match_check_0:  #87 (line in Coconut source)
                        if not _coconut_match_temp_2:  #87 (line in Coconut source)
                            if TYPE_CHECKING:  #87 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_1, Nothing)  #87 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_self_match(Nothing, _coconut_match_temp_1)  #87 (line in Coconut source)
                            else:  #87 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_self_match(Nothing, _coconut_match_temp_1)  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                        if _coconut_match_check_0:  #87 (line in Coconut source)
                            _coconut_match_check_0 = False  #87 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #87 (line in Coconut source)
                                if _coconut_match_temp_3:  #87 (line in Coconut source)
                                    _coconut_match_check_0 = True  #87 (line in Coconut source)

                            if not _coconut_match_check_0:  #87 (line in Coconut source)
                                if not _coconut_match_temp_3:  #87 (line in Coconut source)
                                    _coconut_match_check_0 = True  #87 (line in Coconut source)





            if _coconut_match_check_0:  #87 (line in Coconut source)

                    return nothing  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #88 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                v = _coconut_sentinel  #88 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #88 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_6  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #88 (line in Coconut source)
                    v = _coconut_match_set_name_v  #88 (line in Coconut source)
            if _coconut_match_check_0 and not ((isinstance)(v, (list, tuple)) and not v):  #88 (line in Coconut source)
                _coconut_match_check_0 = False  #88 (line in Coconut source)

            if _coconut_match_check_0:  #88 (line in Coconut source)

                    if TYPE_CHECKING:  #88 (line in Coconut source)
                        assert (isinstance)(v, (list, tuple)) and not v  #88 (line in Coconut source)
                    return v  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)

            if _coconut_match_check_0:  #89 (line in Coconut source)

                    raise NonTermination()  #90 (line in Coconut source)



        if _coconut_match_check_0 is False:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def some:', _coconut_match_args)  #77 (line in Coconut source)




if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def many(v: T.Any) -> T.Any:  #93 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (ReadP and Parsec
    --  parsers have one); many(Nothing) is Just([]), many([]) is [[]], and
    --  anything else would never finish (as in Haskell) and raises
    --  NonTermination
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_mark_as_match  #100 (line in Coconut source)
    def many(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (ReadP and Parsec
    --  parsers have one); many(Nothing) is Just([]), many([]) is [[]], and
    --  anything else would never finish (as in Haskell) and raises
    --  NonTermination
    """  #93 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #93 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #93 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #93 (line in Coconut source)
        if TYPE_CHECKING:  #93 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #93 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #102 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                v = _coconut_sentinel  #102 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #102 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_7  #102 (line in Coconut source)
                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                    _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #102 (line in Coconut source)
                    v = _coconut_match_set_name_v  #102 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(v, "__many__")):  #102 (line in Coconut source)
                _coconut_match_check_1 = False  #102 (line in Coconut source)

            if _coconut_match_check_1:  #102 (line in Coconut source)

                    if TYPE_CHECKING:  #102 (line in Coconut source)
                        assert (defines)(v, "__many__")  #102 (line in Coconut source)
                    return _coconut_tail_call_of(method(v, "__many__"))()  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #103 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
                if TYPE_CHECKING:  #103 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_sentinel  #103 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_sentinel  #103 (line in Coconut source)
                    _coconut_match_temp_10 = False  # type: _coconut.bool  #103 (line in Coconut source)
                if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #103 (line in Coconut source)
                    _coconut_match_temp_11 = Nothing  #103 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, _coconut_match_temp_11)):  #103 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_11, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_11)  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
                if _coconut_match_check_1:  #103 (line in Coconut source)
                    _coconut_match_check_1 = False  #103 (line in Coconut source)
                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #103 (line in Coconut source)
                        if _coconut_match_temp_9:  #103 (line in Coconut source)
                            _coconut_match_temp_12 = (_coconut_tuple_len(_coconut_match_temp_8) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_8) <= _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_8, i) == _coconut.getattr(_coconut_match_temp_8, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_8, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_8, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_8) == 0  #103 (line in Coconut source)
                            if _coconut_match_temp_12:  #103 (line in Coconut source)
                                _coconut_match_check_1 = True  #103 (line in Coconut source)

                    if not _coconut_match_check_1:  #103 (line in Coconut source)
                        if not _coconut_match_temp_9:  #103 (line in Coconut source)
                            if TYPE_CHECKING:  #103 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_8, Nothing)  #103 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_self_match(Nothing, _coconut_match_temp_8)  #103 (line in Coconut source)
                            else:  #103 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_self_match(Nothing, _coconut_match_temp_8)  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
                        if _coconut_match_check_1:  #103 (line in Coconut source)
                            _coconut_match_check_1 = False  #103 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #103 (line in Coconut source)
                                if _coconut_match_temp_10:  #103 (line in Coconut source)
                                    _coconut_match_check_1 = True  #103 (line in Coconut source)

                            if not _coconut_match_check_1:  #103 (line in Coconut source)
                                if not _coconut_match_temp_10:  #103 (line in Coconut source)
                                    _coconut_match_check_1 = True  #103 (line in Coconut source)





            if _coconut_match_check_1:  #103 (line in Coconut source)

                    return _coconut_tail_call_of(Just)([])  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #104 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                v = _coconut_sentinel  #104 (line in Coconut source)
            if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #104 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_13  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #104 (line in Coconut source)
                    v = _coconut_match_set_name_v  #104 (line in Coconut source)
            if _coconut_match_check_1 and not ((isinstance)(v, (list, tuple)) and not v):  #104 (line in Coconut source)
                _coconut_match_check_1 = False  #104 (line in Coconut source)

            if _coconut_match_check_1:  #104 (line in Coconut source)

                    if TYPE_CHECKING:  #104 (line in Coconut source)
                        assert (isinstance)(v, (list, tuple)) and not v  #104 (line in Coconut source)
                    return _coconut_tail_call_of(type(v))(([],))  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_1 = True  #105 (line in Coconut source)

            if _coconut_match_check_1:  #105 (line in Coconut source)

                    raise NonTermination()  #106 (line in Coconut source)



        if _coconut_match_check_1 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def many:', _coconut_match_args)  #93 (line in Coconut source)




__all__ = ["fmap", "fmapConst", "pure", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "empty", "alt", "optional", "some", "many", "asum", "Const", "getConst", "Identity", "runIdentity", "ZipList", "getZipList"]  #109 (line in Coconut source)

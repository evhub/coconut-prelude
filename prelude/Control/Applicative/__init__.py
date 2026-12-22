#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf952e496

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../../prelude-source/Control/Applicative/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Applicative: the Applicative and Alternative classes, and ZipList.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.classes import bind  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import liftA3  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import seqAr  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import seqAl  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import apFlipped  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import empty  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import alt  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.classes import optional  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.base.foldable import asum  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Control.Arrow import arr  #26 (line in Coconut source)
from prelude.Control.Arrow import fanout  #26 (line in Coconut source)
from prelude.Control.Category import andThen  #27 (line in Coconut source)
from prelude.base.types import Nothing  #28 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import nothing  #28 (line in Coconut source)
from prelude.base.types import NonTermination  #28 (line in Coconut source)
from prelude.base.newtype import Wrapper  #29 (line in Coconut source)
from prelude.Data.Functor.Const import Const  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Data.Functor.Const import getConst  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  # NOQA (re-exported)  #31 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  # NOQA (re-exported)  #31 (line in Coconut source)


class ZipList(_coconut.typing.NamedTuple("ZipList", [("getZipList", '_coconut.typing.Iterable[T.Any]')]), Wrapper):  #34 (line in Coconut source)
    """
    newtype ZipList a = ZipList {getZipList :: [a]}
    -- the Applicative that zips rather than taking all combinations; e.g.
    --  ZipList([f, g]) <*> ZipList([x, y]) == ZipList([f(x), g(y)]), and
    --  pure(x) is the infinite ZipList(repeat(x))
    """  #40 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('getZipList',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        getZipList: _coconut.typing.Iterable[T.Any]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipList,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    @_coconut_tco  #41 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> ZipList:  #41 (line in Coconut source)
        return _coconut_tail_call_of(ZipList)(_to_list_if_sized(self.getZipList, map(func, self.getZipList)))  #41 (line in Coconut source)


    @classmethod  #45 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> ZipList:  #46 (line in Coconut source)
        return _coconut_tail_call_of(ZipList)(cycle((x,)))  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __ap__(self, other: ZipList) -> ZipList:  #48 (line in Coconut source)
        return _coconut_tail_call_of(ZipList)(_to_list_if_sized(self.getZipList if (isinstance)(self.getZipList, _Sized) else other.getZipList, map(lambda f, x: f(x), self.getZipList, other.getZipList)))  #49 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __mappend__(self, other: ZipList) -> ZipList:  #56 (line in Coconut source)
        from prelude.base.classes import mappend  #57 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #58 (line in Coconut source)


    def __alt__(self, other: ZipList) -> ZipList:  #60 (line in Coconut source)
        _coconut_where_xs_0 = list(self.getZipList)  #61 (line in Coconut source)

        return ZipList(_coconut_where_xs_0 + list(_coconut_iter_getitem(other.getZipList, _coconut.slice(len(_coconut_where_xs_0), None))))  #60 (line in Coconut source)


    @staticmethod  #63 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def __empty__() -> ZipList:  #64 (line in Coconut source)
        return _coconut_tail_call_of(ZipList)([])  #64 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #66 (line in Coconut source)
        return self.getZipList  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #68 (line in Coconut source)
        from prelude.base.foldable import traverse  #69 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(ZipList, traverse(func, list(self.getZipList)))  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipList',))  #70 (line in Coconut source)

def _to_list_if_sized(example: _coconut.typing.Iterable[T.Any], items: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #73 (line in Coconut source)
    return list(items) if (isinstance)(example, _Sized) else items  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_list_if_sized)  #73 (line in Coconut source)


getZipList = ((lambda _coconut_obj: _coconut_obj.getZipList) if TYPE_CHECKING else _coconut.operator.attrgetter("getZipList"))  #77 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def some(v: T.Any) -> T.Any:  #80 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (ReadP and Parsec
    --  parsers have one, as many1); Nothing and empty lists give
    --  themselves, and anything else would never finish (as in Haskell,
    --  where only a lazy type gets an answer) and raises NonTermination
    """  #80 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_mark_as_match  #87 (line in Coconut source)
    def some(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (ReadP and Parsec
    --  parsers have one, as many1); Nothing and empty lists give
    --  themselves, and anything else would never finish (as in Haskell,
    --  where only a lazy type gets an answer) and raises NonTermination
    """  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #80 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #80 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #80 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                v = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #89 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_0  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #89 (line in Coconut source)
                    v = _coconut_match_set_name_v  #89 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(v, "__some__")):  #89 (line in Coconut source)
                _coconut_match_check_0 = False  #89 (line in Coconut source)

            if _coconut_match_check_0:  #89 (line in Coconut source)

                    if TYPE_CHECKING:  #89 (line in Coconut source)
                        assert (defines)(v, "__some__")  #89 (line in Coconut source)
                    return _coconut_tail_call_of(method(v, "__some__"))()  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
                if TYPE_CHECKING:  #90 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #90 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Nothing):  #90 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  #90 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_0 = True  #90 (line in Coconut source)

            if _coconut_match_check_0:  #90 (line in Coconut source)

                    return nothing  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                v = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #91 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_3  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #91 (line in Coconut source)
                    v = _coconut_match_set_name_v  #91 (line in Coconut source)
            if _coconut_match_check_0 and not ((isinstance)(v, (list, tuple)) and not v):  #91 (line in Coconut source)
                _coconut_match_check_0 = False  #91 (line in Coconut source)

            if _coconut_match_check_0:  #91 (line in Coconut source)

                    if TYPE_CHECKING:  #91 (line in Coconut source)
                        assert (isinstance)(v, (list, tuple)) and not v  #91 (line in Coconut source)
                    return v  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_0 = True  #92 (line in Coconut source)

            if _coconut_match_check_0:  #92 (line in Coconut source)

                    raise NonTermination()  #93 (line in Coconut source)



        if _coconut_match_check_0 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def some:', _coconut_match_args)  #80 (line in Coconut source)




if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def many(v: T.Any) -> T.Any:  #96 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (ReadP and Parsec
    --  parsers have one); many(Nothing) is Just([]), many([]) is [[]], and
    --  anything else would never finish (as in Haskell) and raises
    --  NonTermination
    """  #96 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_mark_as_match  #103 (line in Coconut source)
    def many(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (ReadP and Parsec
    --  parsers have one); many(Nothing) is Just([]), many([]) is [[]], and
    --  anything else would never finish (as in Haskell) and raises
    --  NonTermination
    """  #96 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #96 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #96 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #96 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #96 (line in Coconut source)
        if not _coconut_match_check_1:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                v = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #105 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_4  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #105 (line in Coconut source)
                    v = _coconut_match_set_name_v  #105 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(v, "__many__")):  #105 (line in Coconut source)
                _coconut_match_check_1 = False  #105 (line in Coconut source)

            if _coconut_match_check_1:  #105 (line in Coconut source)

                    if TYPE_CHECKING:  #105 (line in Coconut source)
                        assert (defines)(v, "__many__")  #105 (line in Coconut source)
                    return _coconut_tail_call_of(method(v, "__many__"))()  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
                if TYPE_CHECKING:  #106 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Nothing):  #106 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  #106 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_1 = True  #106 (line in Coconut source)

            if _coconut_match_check_1:  #106 (line in Coconut source)

                    return _coconut_tail_call_of(Just)([])  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                v = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #107 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_7  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #107 (line in Coconut source)
                    v = _coconut_match_set_name_v  #107 (line in Coconut source)
            if _coconut_match_check_1 and not ((isinstance)(v, (list, tuple)) and not v):  #107 (line in Coconut source)
                _coconut_match_check_1 = False  #107 (line in Coconut source)

            if _coconut_match_check_1:  #107 (line in Coconut source)

                    if TYPE_CHECKING:  #107 (line in Coconut source)
                        assert (isinstance)(v, (list, tuple)) and not v  #107 (line in Coconut source)
                    return _coconut_tail_call_of(type(v))(([],))  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_1 = True  #108 (line in Coconut source)

            if _coconut_match_check_1:  #108 (line in Coconut source)

                    raise NonTermination()  #109 (line in Coconut source)



        if _coconut_match_check_1 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def many:', _coconut_match_args)  #96 (line in Coconut source)




class WrappedMonad(_coconut.typing.NamedTuple("WrappedMonad", [("unwrapMonad", 'T.Any')])):  #112 (line in Coconut source)
    """
    newtype WrappedMonad m a = WrapMonad {unwrapMonad :: m a}
    -- the Functor, Applicative, and Alternative that a type gets from its
    --  Monad (from __bind__ and __pure__ alone)
    """  #117 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('unwrapMonad',)  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        unwrapMonad: T.Any  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapMonad,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)

    @_coconut_tco  #118 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> WrappedMonad:  #118 (line in Coconut source)
        return _coconut_tail_call_of(WrappedMonad)((bind)(self.unwrapMonad, (_coconut_base_compose(func, (pure, 0, False)))))  #118 (line in Coconut source)


    @staticmethod  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def __pure__(x: T.Any) -> WrappedMonad:  #121 (line in Coconut source)
        return _coconut_tail_call_of(WrappedMonad)(pure(x))  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __ap__(self, other: WrappedMonad) -> WrappedMonad:  #123 (line in Coconut source)
        return _coconut_tail_call_of(WrappedMonad)((bind)(self.unwrapMonad, (lambda f: (bind)(other.unwrapMonad, (_coconut_base_compose(f, (pure, 0, False)))))))  #124 (line in Coconut source)


    @_coconut_tco  #126 (line in Coconut source)
    def __bind__(self, func: T.Any) -> WrappedMonad:  #126 (line in Coconut source)
        return _coconut_tail_call_of(WrappedMonad)((bind)(self.unwrapMonad, (_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.unwrapMonad) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonad")), 0, False)))))  #126 (line in Coconut source)


    @staticmethod  #128 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def __empty__() -> WrappedMonad:  #129 (line in Coconut source)
        return _coconut_tail_call_of(WrappedMonad)(empty)  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __alt__(self, other: WrappedMonad) -> WrappedMonad:  #131 (line in Coconut source)
        return _coconut_tail_call_of(WrappedMonad)(alt(self.unwrapMonad, other.unwrapMonad))  #131 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapMonad',))  #131 (line in Coconut source)

WrapMonad = WrappedMonad  #134 (line in Coconut source)
unwrapMonad = ((lambda _coconut_obj: _coconut_obj.unwrapMonad) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonad"))  #135 (line in Coconut source)


class WrappedArrow(_coconut.typing.NamedTuple("WrappedArrow", [("unwrapArrow", 'T.Any')])):  #138 (line in Coconut source)
    """
    newtype WrappedArrow a b c = WrapArrow {unwrapArrow :: a b c}
    -- the Functor and Applicative (over its output) of any arrow
    """  #142 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('unwrapArrow',)  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        unwrapArrow: T.Any  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapArrow,) = _coconut.data_field_getters(1)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)

    @_coconut_tco  #143 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> WrappedArrow:  #143 (line in Coconut source)
        return _coconut_tail_call_of(WrappedArrow)((andThen)(self.unwrapArrow, arr(func)))  #143 (line in Coconut source)


    @staticmethod  #145 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def __pure__(x: T.Any) -> WrappedArrow:  #146 (line in Coconut source)
        return _coconut_tail_call_of(WrappedArrow)(arr(const(x)))  #146 (line in Coconut source)


    @_coconut_tco  #148 (line in Coconut source)
    def __ap__(self, other: WrappedArrow) -> WrappedArrow:  #148 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #149 (line in Coconut source)
        else:  #149 (line in Coconut source)
            @_coconut_tco  #149 (line in Coconut source)
            @_coconut_mark_as_match  #149 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
                _coconut_match_check_2 = False  #149 (line in Coconut source)
                _coconut_match_temp_8 = False  #149 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #149 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #149 (line in Coconut source)
                if TYPE_CHECKING:  #149 (line in Coconut source)
                    f = _coconut_sentinel  #149 (line in Coconut source)
                    x = _coconut_sentinel  #149 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #149 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #149 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #149 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
                if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #149 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #149 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)  #149 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_9[0]  #149 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[1]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_2 = True  #149 (line in Coconut source)
                if _coconut_match_check_2:  #149 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #149 (line in Coconut source)
                        f = _coconut_match_set_name_f  #149 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #149 (line in Coconut source)
                        x = _coconut_match_set_name_x  #149 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_8):  #149 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'WrappedArrow(self.unwrapArrow `fanout` other.unwrapArrow `andThen` arr(def ((f, x)) => f(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)
                if _coconut_match_check_2 is False:  #149 (line in Coconut source)
                    raise _coconut_FunctionMatchError('WrappedArrow(self.unwrapArrow `fanout` other.unwrapArrow `andThen` arr(def ((f, x)) => f(x)))', _coconut_match_args)  #149 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #149 (line in Coconut source)

        return _coconut_tail_call_of(WrappedArrow)((andThen)((fanout)(self.unwrapArrow, other.unwrapArrow), arr(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))))  #149 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapArrow',))  #149 (line in Coconut source)

WrapArrow = WrappedArrow  #152 (line in Coconut source)
unwrapArrow = ((lambda _coconut_obj: _coconut_obj.unwrapArrow) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapArrow"))  #153 (line in Coconut source)


__all__ = ["fmap", "fmapConst", "pure", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "empty", "alt", "optional", "some", "many", "asum", "Const", "getConst", "Identity", "runIdentity", "ZipList", "getZipList", "WrappedMonad", "WrapMonad", "unwrapMonad", "WrappedArrow", "WrapArrow", "unwrapArrow"]  #156 (line in Coconut source)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4e06d7

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../../prelude-source/Control/Applicative/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Applicative: the Applicative and Alternative classes, and ZipList.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from collections.abc import Sized as _Sized  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.classes import Generalizable  # NOQA (re-exported)  #9 (line in Coconut source)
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
from prelude.base.classes import Polymorphic  #26 (line in Coconut source)
from prelude.base.classes import Deferred  #26 (line in Coconut source)
from prelude.base.classes import Empty  #26 (line in Coconut source)
from prelude.base.foldable import _push  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import _pushed  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.base.foldable import asum  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Control.Arrow import arr  #28 (line in Coconut source)
from prelude.Control.Arrow import fanout  #28 (line in Coconut source)
from prelude.Control.Category import andThen  #29 (line in Coconut source)
from prelude.base.types import Maybe  #30 (line in Coconut source)
from prelude.base.types import Nothing  #30 (line in Coconut source)
from prelude.base.types import Just  #30 (line in Coconut source)
from prelude.base.types import nothing  #30 (line in Coconut source)
from prelude.base.types import Either  #30 (line in Coconut source)
from prelude.base.types import Left  #30 (line in Coconut source)
from prelude.base.types import Right  #30 (line in Coconut source)
from prelude.base.types import NonTermination  #30 (line in Coconut source)
from prelude.base.newtype import Wrapper  #31 (line in Coconut source)
from prelude.Data.Functor.Const import Const  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Data.Functor.Const import getConst  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  # NOQA (re-exported)  #33 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  # NOQA (re-exported)  #33 (line in Coconut source)


class ZipList(_coconut.typing.NamedTuple("ZipList", [("getZipList", '_coconut.typing.Iterable[T.Any]')]), Wrapper):  #36 (line in Coconut source)
    """
    newtype ZipList a = ZipList {getZipList :: [a]}
    -- the Applicative that zips rather than taking all combinations; e.g.
    --  ZipList([f, g]) <*> ZipList([x, y]) == ZipList([f(x), g(y)]), and
    --  pure(x) is the infinite ZipList(repeat(x))
    """  #42 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('getZipList',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        getZipList: _coconut.typing.Iterable[T.Any]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipList,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> ZipList:  #43 (line in Coconut source)
        return ZipList(  #43 (line in Coconut source)
            _to_list_if_sized(self.getZipList, map(func, self.getZipList)))  #44 (line in Coconut source)


    @classmethod  #47 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> ZipList:  #48 (line in Coconut source)
        return ZipList(cycle((x,)))  #48 (line in Coconut source)


    def __ap__(self, other: ZipList) -> ZipList:  #50 (line in Coconut source)
        return ZipList(  #51 (line in Coconut source)
            _to_list_if_sized(  #52 (line in Coconut source)
                self.getZipList if (isinstance)(self.getZipList, _Sized) else other.getZipList,  #53 (line in Coconut source)
                map(lambda f, x: f(x), self.getZipList, other.getZipList)))  #54 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __mappend__(self, other: ZipList) -> ZipList:  #58 (line in Coconut source)
        from prelude.base.classes import mappend  #59 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #60 (line in Coconut source)


    def __alt__(self, other: ZipList) -> ZipList:  #62 (line in Coconut source)
        _coconut_where_xs_0 = list(self.getZipList)  #63 (line in Coconut source)

        return ZipList(_coconut_where_xs_0 + list(_coconut_iter_getitem(other.getZipList, _coconut.slice(len(_coconut_where_xs_0), None))))  #62 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __empty__() -> ZipList:  #66 (line in Coconut source)
        return ZipList([])  #66 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #68 (line in Coconut source)
        return self.getZipList  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #70 (line in Coconut source)
        from prelude.base.foldable import traverse  #71 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(ZipList, traverse(func, list(self.getZipList)))  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipList',))  #72 (line in Coconut source)

def _to_list_if_sized(example: _coconut.typing.Iterable[T.Any], items: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #75 (line in Coconut source)
    return list(items) if (isinstance)(example, _Sized) else items  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_list_if_sized)  #75 (line in Coconut source)


getZipList = ((lambda _coconut_obj: _coconut_obj.getZipList) if TYPE_CHECKING else _coconut.operator.attrgetter("getZipList"))  #79 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def some(v: T.Any) -> T.Any:  #82 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (parsers have one),
    --  and otherwise it's v and then many(v). Nothing and empty lists give
    --  themselves, and other Maybes and lists would never finish (as in
    --  Haskell, where only a lazy type gets an answer), so they raise
    --  NonTermination
    """  #82 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'T.Any', "return": 'T.Any'})  #90 (line in Coconut source)
    def some(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (parsers have one),
    --  and otherwise it's v and then many(v). Nothing and empty lists give
    --  themselves, and other Maybes and lists would never finish (as in
    --  Haskell, where only a lazy type gets an answer), so they raise
    --  NonTermination
    """  #82 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #82 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #82 (line in Coconut source)
        while True:  #82 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #82 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
            if not _coconut_match_check_0:  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
                if TYPE_CHECKING:  #92 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #92 (line in Coconut source)
                    v = _coconut_sentinel  #92 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #92 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_0  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_0 = True  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    v = _coconut_match_set_name_v  #92 (line in Coconut source)
                    if (defines)(v, "__some__"):  #92 (line in Coconut source)

                        return _coconut_tail_call_of(method(v, "__some__"))()  #92 (line in Coconut source)
                    else:  #92 (line in Coconut source)
                        _coconut_match_check_0 = False  #92 (line in Coconut source)

            if not _coconut_match_check_0:  #93 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
                if TYPE_CHECKING:  #93 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #93 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Empty):  #93 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Empty, 'Empty', 0)  #93 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)
                if _coconut_match_check_0:  #93 (line in Coconut source)

                    return empty  #93 (line in Coconut source)

            if not _coconut_match_check_0:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
                if TYPE_CHECKING:  #94 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #94 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #94 (line in Coconut source)
                    v = _coconut_sentinel  #94 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #94 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, Polymorphic):  #94 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_3  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    v = _coconut_match_set_name_v  #94 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(v, some)  #94 (line in Coconut source)

            if not _coconut_match_check_0:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
                if TYPE_CHECKING:  #95 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #95 (line in Coconut source)
                    v = _coconut_sentinel  #95 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #95 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, Generalizable):  #95 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_4  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)
                    v = _coconut_match_set_name_v  #95 (line in Coconut source)

                    try:  #95 (line in Coconut source)
                        _coconut_tre_check_0 = some is _coconut_recursive_func_0  #95 (line in Coconut source)
                    except _coconut.NameError:  #95 (line in Coconut source)
                        _coconut_tre_check_0 = False  #95 (line in Coconut source)
                    if _coconut_tre_check_0:  #95 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(v.generalize())  #95 (line in Coconut source)
                        continue  #95 (line in Coconut source)
                    else:  #95 (line in Coconut source)
                        return _coconut_tail_call_of(some)(v.generalize())  #95 (line in Coconut source)


            if not _coconut_match_check_0:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
                if TYPE_CHECKING:  #96 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
                if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #96 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Nothing):  #96 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  #96 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #96 (line in Coconut source)
                            if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)

                    return nothing  #96 (line in Coconut source)

            if not _coconut_match_check_0:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                if TYPE_CHECKING:  #97 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #97 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #97 (line in Coconut source)
                    v = _coconut_sentinel  #97 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #97 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, Just):  #97 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_7  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    v = _coconut_match_set_name_v  #97 (line in Coconut source)

                    raise NonTermination()  #98 (line in Coconut source)

            if not _coconut_match_check_0:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
                if TYPE_CHECKING:  #99 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #99 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #99 (line in Coconut source)
                    v = _coconut_sentinel  #99 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #99 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_8  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_match_check_0:  #99 (line in Coconut source)
                    v = _coconut_match_set_name_v  #99 (line in Coconut source)
                    if (defines)(v, "__bind__") and (defines)(v, "__alt__"):  #99 (line in Coconut source)

                        return _coconut_tail_call_of((bind))(v, (lambda x: (fmap)(lambda xs: [x,] + xs, many(v))))  #99 (line in Coconut source)
                    else:  #99 (line in Coconut source)
                        _coconut_match_check_0 = False  #99 (line in Coconut source)

            if not _coconut_match_check_0:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
                if TYPE_CHECKING:  #100 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #100 (line in Coconut source)
                    v = _coconut_sentinel  #100 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #100 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_9  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_0 = True  #100 (line in Coconut source)
                if _coconut_match_check_0:  #100 (line in Coconut source)
                    v = _coconut_match_set_name_v  #100 (line in Coconut source)
                    if (isinstance)(v, (list, tuple)) and not v:  #100 (line in Coconut source)

                        return v  #100 (line in Coconut source)
                    else:  #100 (line in Coconut source)
                        _coconut_match_check_0 = False  #100 (line in Coconut source)

            if not _coconut_match_check_0:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
                if TYPE_CHECKING:  #101 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_0 = True  #101 (line in Coconut source)
                if _coconut_match_check_0:  #101 (line in Coconut source)

                    raise NonTermination()  #102 (line in Coconut source)



            if _coconut_match_check_0 is False:  #82 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def some:', _coconut_match_args)  #82 (line in Coconut source)
            return None  #82 (line in Coconut source)

    _coconut_recursive_func_0 = some  #82 (line in Coconut source)



if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def many(v: T.Any) -> T.Any:  #105 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (parsers have one),
    --  and otherwise any monad with <|> runs v until it fails, so
    --  many(readTQueue(q)) empties an STM queue. many(Nothing) is Just([]),
    --  many([]) is [[]], and other Maybes and lists would never finish (as
    --  in Haskell), so they raise NonTermination
    """  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'T.Any', "return": 'T.Any'})  #113 (line in Coconut source)
    def many(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (parsers have one),
    --  and otherwise any monad with <|> runs v until it fails, so
    --  many(readTQueue(q)) empties an STM queue. many(Nothing) is Just([]),
    --  many([]) is [[]], and other Maybes and lists would never finish (as
    --  in Haskell), so they raise NonTermination
    """  #105 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #105 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #105 (line in Coconut source)
        while True:  #105 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #105 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #105 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
            if not _coconut_match_check_1:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #115 (line in Coconut source)
                    v = _coconut_sentinel  #115 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #115 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_10  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_1 = True  #115 (line in Coconut source)
                if _coconut_match_check_1:  #115 (line in Coconut source)
                    v = _coconut_match_set_name_v  #115 (line in Coconut source)
                    if (defines)(v, "__many__"):  #115 (line in Coconut source)

                        return _coconut_tail_call_of(method(v, "__many__"))()  #115 (line in Coconut source)
                    else:  #115 (line in Coconut source)
                        _coconut_match_check_1 = False  #115 (line in Coconut source)

            if not _coconut_match_check_1:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
                if TYPE_CHECKING:  #116 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Empty):  #116 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Empty, 'Empty', 0)  #116 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_1 = True  #116 (line in Coconut source)
                if _coconut_match_check_1:  #116 (line in Coconut source)

                    return _coconut_tail_call_of(pure)([])  #116 (line in Coconut source)

            if not _coconut_match_check_1:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #117 (line in Coconut source)
                    v = _coconut_sentinel  #117 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #117 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, Polymorphic):  #117 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_13  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
                if _coconut_match_check_1:  #117 (line in Coconut source)
                    v = _coconut_match_set_name_v  #117 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(v, many)  #117 (line in Coconut source)

            if not _coconut_match_check_1:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
                if TYPE_CHECKING:  #118 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #118 (line in Coconut source)
                    v = _coconut_sentinel  #118 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #118 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, Generalizable):  #118 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_14  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_1 = True  #118 (line in Coconut source)
                if _coconut_match_check_1:  #118 (line in Coconut source)
                    v = _coconut_match_set_name_v  #118 (line in Coconut source)

                    try:  #118 (line in Coconut source)
                        _coconut_tre_check_0 = many is _coconut_recursive_func_1  #118 (line in Coconut source)
                    except _coconut.NameError:  #118 (line in Coconut source)
                        _coconut_tre_check_0 = False  #118 (line in Coconut source)
                    if _coconut_tre_check_0:  #118 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(v.generalize())  #118 (line in Coconut source)
                        continue  #118 (line in Coconut source)
                    else:  #118 (line in Coconut source)
                        return _coconut_tail_call_of(many)(v.generalize())  #118 (line in Coconut source)


            if not _coconut_match_check_1:  #119 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
                if TYPE_CHECKING:  #119 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #119 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #119 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  #119 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #119 (line in Coconut source)
                            if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                _coconut_match_check_1 = True  #119 (line in Coconut source)
                if _coconut_match_check_1:  #119 (line in Coconut source)

                    return _coconut_tail_call_of(Just)([])  #119 (line in Coconut source)

            if not _coconut_match_check_1:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
                if TYPE_CHECKING:  #120 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #120 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #120 (line in Coconut source)
                    v = _coconut_sentinel  #120 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #120 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, Just):  #120 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_17  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
                if _coconut_match_check_1:  #120 (line in Coconut source)
                    v = _coconut_match_set_name_v  #120 (line in Coconut source)

                    raise NonTermination()  #121 (line in Coconut source)

            if not _coconut_match_check_1:  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
                if TYPE_CHECKING:  #122 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #122 (line in Coconut source)
                    v = _coconut_sentinel  #122 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #122 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_18  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_1 = True  #122 (line in Coconut source)
                if _coconut_match_check_1:  #122 (line in Coconut source)
                    v = _coconut_match_set_name_v  #122 (line in Coconut source)
                    if (defines)(v, "__bind__") and (defines)(v, "__alt__"):  #122 (line in Coconut source)

                        return _coconut_tail_call_of(_run_until_failure)(v)  #122 (line in Coconut source)
                    else:  #122 (line in Coconut source)
                        _coconut_match_check_1 = False  #122 (line in Coconut source)

            if not _coconut_match_check_1:  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
                if TYPE_CHECKING:  #123 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #123 (line in Coconut source)
                    v = _coconut_sentinel  #123 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #123 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_19  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_1 = True  #123 (line in Coconut source)
                if _coconut_match_check_1:  #123 (line in Coconut source)
                    v = _coconut_match_set_name_v  #123 (line in Coconut source)
                    if (isinstance)(v, (list, tuple)) and not v:  #123 (line in Coconut source)

                        return _coconut_tail_call_of(type(v))(([],))  #123 (line in Coconut source)
                    else:  #123 (line in Coconut source)
                        _coconut_match_check_1 = False  #123 (line in Coconut source)

            if not _coconut_match_check_1:  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
                if TYPE_CHECKING:  #124 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_1 = True  #124 (line in Coconut source)
                if _coconut_match_check_1:  #124 (line in Coconut source)

                    raise NonTermination()  #125 (line in Coconut source)



            if _coconut_match_check_1 is False:  #105 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def many:', _coconut_match_args)  #105 (line in Coconut source)
            return None  #105 (line in Coconut source)

    _coconut_recursive_func_1 = many  #105 (line in Coconut source)



if TYPE_CHECKING:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def _accumulate(acc: T.Any, result: Maybe[T.Any]) -> Either[T.Any, T.List[T.Any]]:  #128 (line in Coconut source)
        """A step of a loopM that collects the results of optional(p)."""  #128 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #128 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(acc: T.Any, result: Maybe[T.Any]) -> None:  #128 (line in Coconut source)
        if _coconut.isinstance(result, Just) or _coconut.isinstance(result, Nothing):  #128 (line in Coconut source)
            pass  #128 (line in Coconut source)
        else:  #128 (line in Coconut source)
            _coconut.match_must_be_total(result)  #128 (line in Coconut source)

else:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('2 acc, result', {"acc": 'T.Any', "result": 'Maybe[T.Any]', "return": 'Either[T.Any, T.List[T.Any]]'})  #129 (line in Coconut source)
    def _accumulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        """A step of a loopM that collects the results of optional(p)."""  #128 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        if TYPE_CHECKING:  #128 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #128 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        if not _coconut_match_check_2:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #131 (line in Coconut source)
                acc = _coconut_sentinel  #131 (line in Coconut source)
                x = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #131 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Just):  #131 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  #131 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_2 = True  #131 (line in Coconut source)
            if _coconut_match_check_2:  #131 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_push(acc, x))  #131 (line in Coconut source)

        if not _coconut_match_check_2:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #132 (line in Coconut source)
                acc = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Nothing):  #132 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  #132 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_2 = True  #132 (line in Coconut source)
            if _coconut_match_check_2:  #132 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #132 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_pushed(acc))  #132 (line in Coconut source)



        if _coconut_match_check_2 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _accumulate:', _coconut_match_args)  #128 (line in Coconut source)




@_coconut_tco  #135 (line in Coconut source)
def _run_until_failure(v: T.Any) -> T.Any:  #135 (line in Coconut source)
    from prelude.Control.Monad.Extra import loopM  #136 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda acc: (fmap)(_coconut_partial(_accumulate, acc), optional(v)), ())  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_until_failure)  #135 (line in Coconut source)


class WrappedMonad(_coconut.typing.NamedTuple("WrappedMonad", [("unwrapMonad", 'T.Any')])):  #140 (line in Coconut source)
    """
    newtype WrappedMonad m a = WrapMonad {unwrapMonad :: m a}
    -- the Functor, Applicative, and Alternative that a type gets from its
    --  Monad (from __bind__ and __pure__ alone)
    """  #145 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('unwrapMonad',)  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        unwrapMonad: T.Any  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapMonad,) = _coconut.data_field_getters(1)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> WrappedMonad:  #146 (line in Coconut source)
        return WrappedMonad((bind)(self.unwrapMonad, (_coconut_base_compose(func, (pure, 0, False)))))  #146 (line in Coconut source)


    @staticmethod  #148 (line in Coconut source)
    def __pure__(x: T.Any) -> WrappedMonad:  #149 (line in Coconut source)
        return WrappedMonad(pure(x))  #149 (line in Coconut source)


    def __ap__(self, other: WrappedMonad) -> WrappedMonad:  #151 (line in Coconut source)
        return WrappedMonad((bind)(self.unwrapMonad, (lambda f: (bind)(other.unwrapMonad, (_coconut_base_compose(f, (pure, 0, False)))))))  #152 (line in Coconut source)


    def __bind__(self, func: T.Any) -> WrappedMonad:  #154 (line in Coconut source)
        return WrappedMonad((bind)(self.unwrapMonad, (_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.unwrapMonad) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonad")), 0, False)))))  #154 (line in Coconut source)


    @staticmethod  #156 (line in Coconut source)
    def __empty__() -> WrappedMonad:  #157 (line in Coconut source)
        return WrappedMonad(empty)  #157 (line in Coconut source)


    def __alt__(self, other: WrappedMonad) -> WrappedMonad:  #159 (line in Coconut source)
        return WrappedMonad(alt(self.unwrapMonad, other.unwrapMonad))  #159 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapMonad',))  #159 (line in Coconut source)

WrapMonad = WrappedMonad  #162 (line in Coconut source)
unwrapMonad = ((lambda _coconut_obj: _coconut_obj.unwrapMonad) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonad"))  #163 (line in Coconut source)


class WrappedArrow(_coconut.typing.NamedTuple("WrappedArrow", [("unwrapArrow", 'T.Any')])):  #166 (line in Coconut source)
    """
    newtype WrappedArrow a b c = WrapArrow {unwrapArrow :: a b c}
    -- the Functor and Applicative (over its output) of any arrow
    """  #170 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('unwrapArrow',)  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        unwrapArrow: T.Any  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapArrow,) = _coconut.data_field_getters(1)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> WrappedArrow:  #171 (line in Coconut source)
        return WrappedArrow((andThen)(self.unwrapArrow, arr(func)))  #171 (line in Coconut source)


    @staticmethod  #173 (line in Coconut source)
    def __pure__(x: T.Any) -> WrappedArrow:  #174 (line in Coconut source)
        return WrappedArrow(arr(const(x)))  #174 (line in Coconut source)


    def __ap__(self, other: WrappedArrow) -> WrappedArrow:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #177 (line in Coconut source)
        else:  #177 (line in Coconut source)
            @_coconut_tco  #177 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #177 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)
                _coconut_match_check_3 = False  #177 (line in Coconut source)
                if TYPE_CHECKING:  #177 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #177 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #177 (line in Coconut source)
                    f = _coconut_sentinel  #177 (line in Coconut source)
                    x = _coconut_sentinel  #177 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #177 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #177 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
                if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #177 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2):  #177 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_24[0]  #177 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[1]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_3 = True  #177 (line in Coconut source)
                if _coconut_match_check_3:  #177 (line in Coconut source)
                    f = _coconut_match_set_name_f  #177 (line in Coconut source)
                    x = _coconut_match_set_name_x  #177 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #177 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'WrappedArrow(self.unwrapArrow `fanout` other.unwrapArrow `andThen` arr(def ((f, x)) => f(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)
                if _coconut_match_check_3 is False:  #177 (line in Coconut source)
                    raise _coconut_FunctionMatchError('WrappedArrow(self.unwrapArrow `fanout` other.unwrapArrow `andThen` arr(def ((f, x)) => f(x)))', _coconut_match_args)  #177 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #177 (line in Coconut source)

        return WrappedArrow((andThen)((fanout)(self.unwrapArrow, other.unwrapArrow), arr(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))))  #177 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapArrow',))  #177 (line in Coconut source)

WrapArrow = WrappedArrow  #180 (line in Coconut source)
unwrapArrow = ((lambda _coconut_obj: _coconut_obj.unwrapArrow) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapArrow"))  #181 (line in Coconut source)


__all__ = [  #184 (line in Coconut source)
    "fmap",  #185 (line in Coconut source)
    "fmapConst",  #186 (line in Coconut source)
    "pure",  #187 (line in Coconut source)
    "ap",  #188 (line in Coconut source)
    "liftA",  #189 (line in Coconut source)
    "liftA2",  #190 (line in Coconut source)
    "liftA3",  #191 (line in Coconut source)
    "seqAr",  #192 (line in Coconut source)
    "seqAl",  #193 (line in Coconut source)
    "apFlipped",  #194 (line in Coconut source)
    "empty",  #195 (line in Coconut source)
    "alt",  #196 (line in Coconut source)
    "optional",  #197 (line in Coconut source)
    "some",  #198 (line in Coconut source)
    "many",  #199 (line in Coconut source)
    "asum",  #200 (line in Coconut source)
    "Const",  #201 (line in Coconut source)
    "getConst",  #202 (line in Coconut source)
    "Identity",  #203 (line in Coconut source)
    "runIdentity",  #204 (line in Coconut source)
    "ZipList",  #205 (line in Coconut source)
    "getZipList",  #206 (line in Coconut source)
    "WrappedMonad",  #207 (line in Coconut source)
    "WrapMonad",  #208 (line in Coconut source)
    "unwrapMonad",  #209 (line in Coconut source)
    "WrappedArrow",  #210 (line in Coconut source)
    "WrapArrow",  #211 (line in Coconut source)
    "unwrapArrow"]  #212 (line in Coconut source)

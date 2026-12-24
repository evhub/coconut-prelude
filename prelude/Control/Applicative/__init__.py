#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf8390bc9

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Control/Applicative/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Applicative: the Applicative and Alternative classes, and ZipList.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.foldable import is_finite  #7 (line in Coconut source)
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
from prelude.base.newtype import Wrapper  #40 (line in Coconut source)
from prelude.Data.Functor.Const import Const  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Functor.Const import getConst  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  # NOQA (re-exported)  #42 (line in Coconut source)


class ZipList(_coconut.typing.NamedTuple("ZipList", [("getZipList", '_coconut.typing.Iterable[T.Any]')]), Wrapper):  #45 (line in Coconut source)
    """
    newtype ZipList a = ZipList {getZipList :: [a]}
    -- the Applicative that zips rather than taking all combinations; e.g.
    --  ZipList([f, g]) <*> ZipList([x, y]) == ZipList([f(x), g(y)]), and
    --  pure(x) is the infinite ZipList(repeat(x))
    """  #51 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('getZipList',)  #45 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        getZipList: _coconut.typing.Iterable[T.Any]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipList,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> ZipList:  #52 (line in Coconut source)
        return ZipList(  #52 (line in Coconut source)
            _to_list_if_sized(self.getZipList, map(func, self.getZipList)))  #53 (line in Coconut source)


    @classmethod  #56 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> ZipList:  #57 (line in Coconut source)
        return ZipList(cycle((x,)))  #57 (line in Coconut source)


    def __ap__(self, other: ZipList) -> ZipList:  #59 (line in Coconut source)
        return ZipList(  #60 (line in Coconut source)
            _to_list_if_sized(  #61 (line in Coconut source)
                self.getZipList if is_finite(self.getZipList) else other.getZipList,  #62 (line in Coconut source)
                map(lambda f, x: f(x), self.getZipList, other.getZipList)))  #63 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __mappend__(self, other: ZipList) -> ZipList:  #67 (line in Coconut source)
        from prelude.base.classes import mappend  #68 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #69 (line in Coconut source)


    def __alt__(self, other: ZipList) -> ZipList:  #71 (line in Coconut source)
        _coconut_where_xs_0 = list(self.getZipList)  #74 (line in Coconut source)

        return ZipList(  #71 (line in Coconut source)
            _coconut_where_xs_0 + list(_coconut_iter_getitem(other.getZipList, _coconut.slice(len(_coconut_where_xs_0), None))))  #72 (line in Coconut source)


    @staticmethod  #76 (line in Coconut source)
    def __empty__() -> ZipList:  #77 (line in Coconut source)
        return ZipList([])  #77 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #79 (line in Coconut source)
        return self.getZipList  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #81 (line in Coconut source)
        from prelude.base.foldable import traverse  #82 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(ZipList, traverse(func, list(self.getZipList)))  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipList',))  #83 (line in Coconut source)

def _to_list_if_sized(example: _coconut.typing.Iterable[T.Any], items: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #86 (line in Coconut source)
    return list(items) if is_finite(example) else items  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_list_if_sized)  #86 (line in Coconut source)


getZipList = ((lambda _coconut_obj: _coconut_obj.getZipList) if TYPE_CHECKING else _coconut.operator.attrgetter("getZipList"))  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _is_monad_plus(v: T.Any) -> bool:  #93 (line in Coconut source)
# (<|> goes through a transformer that doesn't define its own)
    if TYPE_CHECKING:  #95 (line in Coconut source)
        return (defines)(v, "__bind__") and ((defines)(v, "__alt__") or (defines)(v, "__controlT__"))  #95 (line in Coconut source)
    else:  #95 (line in Coconut source)
        _coconut_tail_operand_0 = (defines)(v, "__bind__")  #95 (line in Coconut source)
        if not _coconut_tail_operand_0:  #95 (line in Coconut source)
            return _coconut_tail_operand_0  #95 (line in Coconut source)
        _coconut_tail_operand_0 = (defines)(v, "__alt__")  #95 (line in Coconut source)
        if _coconut_tail_operand_0:  #95 (line in Coconut source)
            return _coconut_tail_operand_0  #95 (line in Coconut source)
        return _coconut_tail_call_of((defines))(v, "__controlT__")  #95 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_monad_plus)  #93 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def some(v: T.Any) -> T.Any:  #98 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (parsers have one),
    --  and otherwise it's v and then many(v). Nothing and empty lists give
    --  themselves, and other Maybes and lists would never finish (as in
    --  Haskell, where only a lazy type gets an answer), so they raise
    --  NonTermination
    """  #98 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_v_0 = v  #108 (line in Coconut source)
        if (defines)(_coconut_case_v_0, "__some__"):  #108 (line in Coconut source)
            return method(_coconut_case_v_0, "__some__")()  #108 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Empty, _coconut.typing.cast(Empty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #109 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_0):  #109 (line in Coconut source)
            return empty  #109 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_1):  #110 (line in Coconut source)
            _coconut_case_v_1 = _coconut_sentinel  #110 (line in Coconut source)
            return Deferred(_coconut_case_v_1, some)  #110 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_2):  #111 (line in Coconut source)
            _coconut_case_v_2 = _coconut_sentinel  #111 (line in Coconut source)
            return some(_coconut_case_v_2.generalize())  #111 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #112 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_3):  #112 (line in Coconut source)
            return nothing  #112 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Just, _coconut.typing.cast(Just, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #113 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_4):  #113 (line in Coconut source)
            _coconut_case_v_3 = _coconut_sentinel  #113 (line in Coconut source)
            raise NonTermination()  #114 (line in Coconut source)
        _coconut_case_v_4 = _coconut_sentinel  #115 (line in Coconut source)
        if _is_monad_plus(_coconut_case_v_4):  #115 (line in Coconut source)
            return (bind)(_coconut_case_v_4, (lambda x: (fmap)(lambda xs: [x,] + xs, many(_coconut_case_v_4))))  #115 (line in Coconut source)
        _coconut_case_v_5 = _coconut_sentinel  #116 (line in Coconut source)
        if (isinstance)(_coconut_case_v_5, (list, tuple)) and not _coconut_case_v_5:  #116 (line in Coconut source)
            return _coconut_case_v_5  #116 (line in Coconut source)
        raise NonTermination()  #118 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'T.Any', "return": 'T.Any'})  #98 (line in Coconut source)
    def some(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (parsers have one),
    --  and otherwise it's v and then many(v). Nothing and empty lists give
    --  themselves, and other Maybes and lists would never finish (as in
    --  Haskell, where only a lazy type gets an answer), so they raise
    --  NonTermination
    """  #98 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #98 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #98 (line in Coconut source)
        while True:  #98 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #98 (line in Coconut source)
            if not _coconut_match_check_0:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #108 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_0  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)
                    v = _coconut_match_set_name_v  #108 (line in Coconut source)
                    if (defines)(v, "__some__"):  #108 (line in Coconut source)

                        return _coconut_tail_call_of(method(v, "__some__"))()  #108 (line in Coconut source)
                    else:  #108 (line in Coconut source)
                        _coconut_match_check_0 = False  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
                if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Empty):  #109 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #109 (line in Coconut source)
                            if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)

                    return empty  #109 (line in Coconut source)

            if not _coconut_match_check_0:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #110 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, Polymorphic):  #110 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_3  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
                if _coconut_match_check_0:  #110 (line in Coconut source)
                    v = _coconut_match_set_name_v  #110 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(v, some)  #110 (line in Coconut source)

            if not _coconut_match_check_0:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #111 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, Generalizable):  #111 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_4  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_match_check_0:  #111 (line in Coconut source)
                    v = _coconut_match_set_name_v  #111 (line in Coconut source)

                    try:  #111 (line in Coconut source)
                        _coconut_tre_check_0 = some is _coconut_recursive_func_0  #111 (line in Coconut source)
                    except _coconut.NameError:  #111 (line in Coconut source)
                        _coconut_tre_check_0 = False  #111 (line in Coconut source)
                    if _coconut_tre_check_0:  #111 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(v.generalize())  #111 (line in Coconut source)
                        continue  #111 (line in Coconut source)
                    else:  #111 (line in Coconut source)
                        return _coconut_tail_call_of(some)(v.generalize())  #111 (line in Coconut source)


            if not _coconut_match_check_0:  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
                if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #112 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Nothing):  #112 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #112 (line in Coconut source)
                            if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                _coconut_match_check_0 = True  #112 (line in Coconut source)
                if _coconut_match_check_0:  #112 (line in Coconut source)

                    return nothing  #112 (line in Coconut source)

            if not _coconut_match_check_0:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #113 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, Just):  #113 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_7  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)
                    v = _coconut_match_set_name_v  #113 (line in Coconut source)

                    raise NonTermination()  #114 (line in Coconut source)

            if not _coconut_match_check_0:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #115 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_8  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    v = _coconut_match_set_name_v  #115 (line in Coconut source)
                    if _is_monad_plus(v):  #115 (line in Coconut source)

                        return _coconut_tail_call_of((bind))(v, (lambda x: (fmap)(lambda xs: [x,] + xs, many(v))))  #115 (line in Coconut source)
                    else:  #115 (line in Coconut source)
                        _coconut_match_check_0 = False  #115 (line in Coconut source)

            if not _coconut_match_check_0:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #116 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_9  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_0 = True  #116 (line in Coconut source)
                if _coconut_match_check_0:  #116 (line in Coconut source)
                    v = _coconut_match_set_name_v  #116 (line in Coconut source)
                    if (isinstance)(v, (list, tuple)) and not v:  #116 (line in Coconut source)

                        return v  #116 (line in Coconut source)
                    else:  #116 (line in Coconut source)
                        _coconut_match_check_0 = False  #116 (line in Coconut source)

            if not _coconut_match_check_0:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
                if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_0 = True  #117 (line in Coconut source)
                if _coconut_match_check_0:  #117 (line in Coconut source)

                    raise NonTermination()  #118 (line in Coconut source)



            if _coconut_match_check_0 is False:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def some', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)
            return None  #98 (line in Coconut source)

    _coconut_recursive_func_0 = some  #98 (line in Coconut source)



if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def many(v: T.Any) -> T.Any:  #121 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (parsers have one),
    --  and otherwise any monad with <|> runs v until it fails, so
    --  many(readTQueue(q)) empties an STM queue. many(Nothing) is Just([]),
    --  many([]) is [[]], and other Maybes and lists would never finish (as
    --  in Haskell), so they raise NonTermination
    """  #121 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_v_6 = v  #131 (line in Coconut source)
        if (defines)(_coconut_case_v_6, "__many__"):  #131 (line in Coconut source)
            return method(_coconut_case_v_6, "__many__")()  #131 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Empty, _coconut.typing.cast(Empty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #132 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_5):  #132 (line in Coconut source)
            return pure([])  #132 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #133 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_6):  #133 (line in Coconut source)
            _coconut_case_v_7 = _coconut_sentinel  #133 (line in Coconut source)
            return Deferred(_coconut_case_v_7, many)  #133 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #134 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_7):  #134 (line in Coconut source)
            _coconut_case_v_8 = _coconut_sentinel  #134 (line in Coconut source)
            return many(_coconut_case_v_8.generalize())  #134 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #135 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_8):  #135 (line in Coconut source)
            return Just([])  #135 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Just, _coconut.typing.cast(Just, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #136 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_9):  #136 (line in Coconut source)
            _coconut_case_v_9 = _coconut_sentinel  #136 (line in Coconut source)
            raise NonTermination()  #137 (line in Coconut source)
        _coconut_case_v_10 = _coconut_sentinel  #138 (line in Coconut source)
        if _is_monad_plus(_coconut_case_v_10):  #138 (line in Coconut source)
            return _run_until_failure(_coconut_case_v_10)  #138 (line in Coconut source)
        _coconut_case_v_11 = _coconut_sentinel  #139 (line in Coconut source)
        if (isinstance)(_coconut_case_v_11, (list, tuple)) and not _coconut_case_v_11:  #139 (line in Coconut source)
            return type(_coconut_case_v_11)(([],))  #139 (line in Coconut source)
        raise NonTermination()  #141 (line in Coconut source)


else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'T.Any', "return": 'T.Any'})  #121 (line in Coconut source)
    def many(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (parsers have one),
    --  and otherwise any monad with <|> runs v until it fails, so
    --  many(readTQueue(q)) empties an STM queue. many(Nothing) is Just([]),
    --  many([]) is [[]], and other Maybes and lists would never finish (as
    --  in Haskell), so they raise NonTermination
    """  #121 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #121 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #121 (line in Coconut source)
        while True:  #121 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #121 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
            if not _coconut_match_check_1:  #131 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #131 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_10  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_1 = True  #131 (line in Coconut source)
                if _coconut_match_check_1:  #131 (line in Coconut source)
                    v = _coconut_match_set_name_v  #131 (line in Coconut source)
                    if (defines)(v, "__many__"):  #131 (line in Coconut source)

                        return _coconut_tail_call_of(method(v, "__many__"))()  #131 (line in Coconut source)
                    else:  #131 (line in Coconut source)
                        _coconut_match_check_1 = False  #131 (line in Coconut source)

            if not _coconut_match_check_1:  #132 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
                if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #132 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Empty):  #132 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_1 = True  #132 (line in Coconut source)
                if _coconut_match_check_1:  #132 (line in Coconut source)

                    return _coconut_tail_call_of(pure)([])  #132 (line in Coconut source)

            if not _coconut_match_check_1:  #133 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #133 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, Polymorphic):  #133 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_13  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_1 = True  #133 (line in Coconut source)
                if _coconut_match_check_1:  #133 (line in Coconut source)
                    v = _coconut_match_set_name_v  #133 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(v, many)  #133 (line in Coconut source)

            if not _coconut_match_check_1:  #134 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #134 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, Generalizable):  #134 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_14  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_1 = True  #134 (line in Coconut source)
                if _coconut_match_check_1:  #134 (line in Coconut source)
                    v = _coconut_match_set_name_v  #134 (line in Coconut source)

                    try:  #134 (line in Coconut source)
                        _coconut_tre_check_0 = many is _coconut_recursive_func_1  #134 (line in Coconut source)
                    except _coconut.NameError:  #134 (line in Coconut source)
                        _coconut_tre_check_0 = False  #134 (line in Coconut source)
                    if _coconut_tre_check_0:  #134 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(v.generalize())  #134 (line in Coconut source)
                        continue  #134 (line in Coconut source)
                    else:  #134 (line in Coconut source)
                        return _coconut_tail_call_of(many)(v.generalize())  #134 (line in Coconut source)


            if not _coconut_match_check_1:  #135 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
                if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #135 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #135 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #135 (line in Coconut source)
                            if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                _coconut_match_check_1 = True  #135 (line in Coconut source)
                if _coconut_match_check_1:  #135 (line in Coconut source)

                    return _coconut_tail_call_of(Just)([])  #135 (line in Coconut source)

            if not _coconut_match_check_1:  #136 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #136 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, Just):  #136 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_17  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_1 = True  #136 (line in Coconut source)
                if _coconut_match_check_1:  #136 (line in Coconut source)
                    v = _coconut_match_set_name_v  #136 (line in Coconut source)

                    raise NonTermination()  #137 (line in Coconut source)

            if not _coconut_match_check_1:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #138 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_18  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_1 = True  #138 (line in Coconut source)
                if _coconut_match_check_1:  #138 (line in Coconut source)
                    v = _coconut_match_set_name_v  #138 (line in Coconut source)
                    if _is_monad_plus(v):  #138 (line in Coconut source)

                        return _coconut_tail_call_of(_run_until_failure)(v)  #138 (line in Coconut source)
                    else:  #138 (line in Coconut source)
                        _coconut_match_check_1 = False  #138 (line in Coconut source)

            if not _coconut_match_check_1:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #139 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_19  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_1 = True  #139 (line in Coconut source)
                if _coconut_match_check_1:  #139 (line in Coconut source)
                    v = _coconut_match_set_name_v  #139 (line in Coconut source)
                    if (isinstance)(v, (list, tuple)) and not v:  #139 (line in Coconut source)

                        return _coconut_tail_call_of(type(v))(([],))  #139 (line in Coconut source)
                    else:  #139 (line in Coconut source)
                        _coconut_match_check_1 = False  #139 (line in Coconut source)

            if not _coconut_match_check_1:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_1 = True  #140 (line in Coconut source)
                if _coconut_match_check_1:  #140 (line in Coconut source)

                    raise NonTermination()  #141 (line in Coconut source)



            if _coconut_match_check_1 is False:  #121 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def many', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)
            return None  #121 (line in Coconut source)

    _coconut_recursive_func_1 = many  #121 (line in Coconut source)



if TYPE_CHECKING:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def _accumulate(acc: T.Any, result: Maybe[T.Any]) -> Either[T.Any, T.List[T.Any]]:  #144 (line in Coconut source)
        """A step of a loopM that collects the results of optional(p)."""  #144 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #144 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(result, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #144 (line in Coconut source)
                pass  #144 (line in Coconut source)
            else:  #144 (line in Coconut source)
                _coconut.match_must_be_total(result)  #144 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #148 (line in Coconut source)
        if _coconut.isinstance(result, Just):  #147 (line in Coconut source)
            x = _coconut.fields_of(Just)(result)[0]  #147 (line in Coconut source)
            return Left(_push(acc, x))  #147 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #148 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_10):  #148 (line in Coconut source)
            return Right(_pushed(acc))  #148 (line in Coconut source)


        raise _coconut.NotImplementedError  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    @_coconut_match_params('2 acc, result', {"acc": 'T.Any', "result": 'Maybe[T.Any]', "return": 'Either[T.Any, T.List[T.Any]]'})  #144 (line in Coconut source)
    def _accumulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
        """A step of a loopM that collects the results of optional(p)."""  #144 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
        if not _coconut_match_check_2:  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #147 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Just):  #147 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #147 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_2 = True  #147 (line in Coconut source)
            if _coconut_match_check_2:  #147 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #147 (line in Coconut source)
                x = _coconut_match_set_name_x  #147 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_push(acc, x))  #147 (line in Coconut source)

        if not _coconut_match_check_2:  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Nothing):  #148 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #148 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_2 = True  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #148 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_pushed(acc))  #148 (line in Coconut source)



        if _coconut_match_check_2 is False:  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _accumulate', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)




@_coconut_tco  #151 (line in Coconut source)
def _run_until_failure(v: T.Any) -> T.Any:  #151 (line in Coconut source)
    from prelude.Control.Monad.Extra import loopM  #152 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda acc: (fmap)(_coconut_partial(_accumulate, acc), optional(v)), ())  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_until_failure)  #151 (line in Coconut source)


class WrappedMonad(_coconut.typing.NamedTuple("WrappedMonad", [("unwrapMonad", 'T.Any')])):  #156 (line in Coconut source)
    """
    newtype WrappedMonad m a = WrapMonad {unwrapMonad :: m a}
    -- the Functor, Applicative, and Alternative that a type gets from its
    --  Monad (from __bind__ and __pure__ alone)
    """  #161 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('unwrapMonad',)  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        unwrapMonad: T.Any  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapMonad,) = _coconut.data_field_getters(1)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> WrappedMonad:  #162 (line in Coconut source)
        return WrappedMonad(  #162 (line in Coconut source)
            (bind)(self.unwrapMonad, (_coconut_base_compose(func, (pure, 0, False)))))  #163 (line in Coconut source)


    @staticmethod  #166 (line in Coconut source)
    def __pure__(x: T.Any) -> WrappedMonad:  #167 (line in Coconut source)
        return WrappedMonad(pure(x))  #167 (line in Coconut source)


    def __ap__(self, other: WrappedMonad) -> WrappedMonad:  #169 (line in Coconut source)
        return WrappedMonad(  #170 (line in Coconut source)
            (bind)(self.unwrapMonad, (lambda f: (bind)(other.unwrapMonad, (_coconut_base_compose(f, (pure, 0, False)))))))  #171 (line in Coconut source)


    def __bind__(self, func: T.Any) -> WrappedMonad:  #174 (line in Coconut source)
        return WrappedMonad(  #174 (line in Coconut source)
            (bind)(self.unwrapMonad, (_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.unwrapMonad) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonad")), 0, False)))))  #175 (line in Coconut source)


    @staticmethod  #178 (line in Coconut source)
    def __empty__() -> WrappedMonad:  #179 (line in Coconut source)
        return WrappedMonad(empty)  #179 (line in Coconut source)


    def __alt__(self, other: WrappedMonad) -> WrappedMonad:  #181 (line in Coconut source)
        return WrappedMonad(  #181 (line in Coconut source)
            alt(self.unwrapMonad, other.unwrapMonad))  #182 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapMonad',))  #181 (line in Coconut source)

WrapMonad = WrappedMonad  #186 (line in Coconut source)
unwrapMonad = ((lambda _coconut_obj: _coconut_obj.unwrapMonad) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonad"))  #187 (line in Coconut source)


class WrappedArrow(_coconut.typing.NamedTuple("WrappedArrow", [("unwrapArrow", 'T.Any')])):  #190 (line in Coconut source)
    """
    newtype WrappedArrow a b c = WrapArrow {unwrapArrow :: a b c}
    -- the Functor and Applicative (over its output) of any arrow
    """  #194 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('unwrapArrow',)  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        unwrapArrow: T.Any  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapArrow,) = _coconut.data_field_getters(1)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> WrappedArrow:  #195 (line in Coconut source)
        return WrappedArrow(  #195 (line in Coconut source)
            (andThen)(self.unwrapArrow, arr(func)))  #196 (line in Coconut source)


    @staticmethod  #199 (line in Coconut source)
    def __pure__(x: T.Any) -> WrappedArrow:  #200 (line in Coconut source)
        return WrappedArrow(arr(const(x)))  #200 (line in Coconut source)


    def __ap__(self, other: WrappedArrow) -> WrappedArrow:  #202 (line in Coconut source)
        if TYPE_CHECKING:  #203 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #206 (line in Coconut source)
        else:  #203 (line in Coconut source)
            @_coconut_tco  #203 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #203 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
                if TYPE_CHECKING:  #203 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #203 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #203 (line in Coconut source)
                    f = _coconut_sentinel  #203 (line in Coconut source)
                    x = _coconut_sentinel  #203 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #203 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #203 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #203 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #203 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2)):  #203 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_24[0]  #203 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24[1]  #203 (line in Coconut source)
                if _coconut_match_kwargs:  #203 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)
                f = _coconut_match_set_name_f  #203 (line in Coconut source)
                x = _coconut_match_set_name_x  #203 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #203 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((f, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #206 (line in Coconut source)

        return WrappedArrow(  #203 (line in Coconut source)
            (andThen)(  #206 (line in Coconut source)
            (fanout)(  #205 (line in Coconut source)
            self.unwrapArrow,  #204 (line in Coconut source)
            other.unwrapArrow),  #205 (line in Coconut source)
            arr(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))))  #206 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapArrow',))  #203 (line in Coconut source)

WrapArrow = WrappedArrow  #210 (line in Coconut source)
unwrapArrow = ((lambda _coconut_obj: _coconut_obj.unwrapArrow) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapArrow"))  #211 (line in Coconut source)


__all__ = [  #214 (line in Coconut source)
    "fmap",  #215 (line in Coconut source)
    "fmapConst",  #216 (line in Coconut source)
    "pure",  #217 (line in Coconut source)
    "ap",  #218 (line in Coconut source)
    "liftA",  #219 (line in Coconut source)
    "liftA2",  #220 (line in Coconut source)
    "liftA3",  #221 (line in Coconut source)
    "seqAr",  #222 (line in Coconut source)
    "seqAl",  #223 (line in Coconut source)
    "apFlipped",  #224 (line in Coconut source)
    "empty",  #225 (line in Coconut source)
    "alt",  #226 (line in Coconut source)
    "optional",  #227 (line in Coconut source)
    "some",  #228 (line in Coconut source)
    "many",  #229 (line in Coconut source)
    "asum",  #230 (line in Coconut source)
    "Const",  #231 (line in Coconut source)
    "getConst",  #232 (line in Coconut source)
    "Identity",  #233 (line in Coconut source)
    "runIdentity",  #234 (line in Coconut source)
    "ZipList",  #235 (line in Coconut source)
    "getZipList",  #236 (line in Coconut source)
    "WrappedMonad",  #237 (line in Coconut source)
    "WrapMonad",  #238 (line in Coconut source)
    "unwrapMonad",  #239 (line in Coconut source)
    "WrappedArrow",  #240 (line in Coconut source)
    "WrapArrow",  #241 (line in Coconut source)
    "unwrapArrow"]  #242 (line in Coconut source)

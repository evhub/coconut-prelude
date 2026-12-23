#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4363f2a

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #36 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #36 (line in Coconut source)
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
                self.getZipList if is_finite(self.getZipList) else other.getZipList,  #53 (line in Coconut source)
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
    return list(items) if is_finite(example) else items  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_list_if_sized)  #75 (line in Coconut source)


getZipList = ((lambda _coconut_obj: _coconut_obj.getZipList) if TYPE_CHECKING else _coconut.operator.attrgetter("getZipList"))  #79 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _is_monad_plus(v: T.Any) -> bool:  #82 (line in Coconut source)
# (<|> goes through a transformer that doesn't define its own)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        return (defines)(v, "__bind__") and ((defines)(v, "__alt__") or (defines)(v, "__controlT__"))  #84 (line in Coconut source)
    else:  #84 (line in Coconut source)
        _coconut_tail_operand_0 = (defines)(v, "__bind__")  #84 (line in Coconut source)
        if not _coconut_tail_operand_0:  #84 (line in Coconut source)
            return _coconut_tail_operand_0  #84 (line in Coconut source)
        _coconut_tail_operand_0 = (defines)(v, "__alt__")  #84 (line in Coconut source)
        if _coconut_tail_operand_0:  #84 (line in Coconut source)
            return _coconut_tail_operand_0  #84 (line in Coconut source)
        return _coconut_tail_call_of((defines))(v, "__controlT__")  #84 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_monad_plus)  #82 (line in Coconut source)


if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def some(v: T.Any) -> T.Any:  #87 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (parsers have one),
    --  and otherwise it's v and then many(v). Nothing and empty lists give
    --  themselves, and other Maybes and lists would never finish (as in
    --  Haskell, where only a lazy type gets an answer), so they raise
    --  NonTermination
    """  #87 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_v_0 = v  #97 (line in Coconut source)
        if (defines)(_coconut_case_v_0, "__some__"):  #97 (line in Coconut source)
            return method(_coconut_case_v_0, "__some__")()  #97 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Empty, _coconut.typing.cast(Empty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #98 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_0):  #98 (line in Coconut source)
            return empty  #98 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #99 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_1):  #99 (line in Coconut source)
            _coconut_case_v_1 = _coconut_sentinel  #99 (line in Coconut source)
            return Deferred(_coconut_case_v_1, some)  #99 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_2):  #100 (line in Coconut source)
            _coconut_case_v_2 = _coconut_sentinel  #100 (line in Coconut source)
            return some(_coconut_case_v_2.generalize())  #100 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #101 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_3):  #101 (line in Coconut source)
            return nothing  #101 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Just, _coconut.typing.cast(Just, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #102 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_4):  #102 (line in Coconut source)
            _coconut_case_v_3 = _coconut_sentinel  #102 (line in Coconut source)
            raise NonTermination()  #103 (line in Coconut source)
        _coconut_case_v_4 = _coconut_sentinel  #104 (line in Coconut source)
        if _is_monad_plus(_coconut_case_v_4):  #104 (line in Coconut source)
            return (bind)(_coconut_case_v_4, (lambda x: (fmap)(lambda xs: [x,] + xs, many(_coconut_case_v_4))))  #104 (line in Coconut source)
        _coconut_case_v_5 = _coconut_sentinel  #105 (line in Coconut source)
        if (isinstance)(_coconut_case_v_5, (list, tuple)) and not _coconut_case_v_5:  #105 (line in Coconut source)
            return _coconut_case_v_5  #105 (line in Coconut source)
        raise NonTermination()  #107 (line in Coconut source)


else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'T.Any', "return": 'T.Any'})  #95 (line in Coconut source)
    def some(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (parsers have one),
    --  and otherwise it's v and then many(v). Nothing and empty lists give
    --  themselves, and other Maybes and lists would never finish (as in
    --  Haskell, where only a lazy type gets an answer), so they raise
    --  NonTermination
    """  #87 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #87 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #87 (line in Coconut source)
        while True:  #87 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #87 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
            if not _coconut_match_check_0:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #97 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_0  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    v = _coconut_match_set_name_v  #97 (line in Coconut source)
                    if (defines)(v, "__some__"):  #97 (line in Coconut source)

                        return _coconut_tail_call_of(method(v, "__some__"))()  #97 (line in Coconut source)
                    else:  #97 (line in Coconut source)
                        _coconut_match_check_0 = False  #97 (line in Coconut source)

            if not _coconut_match_check_0:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #98 (line in Coconut source)
                if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #98 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Empty):  #98 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #98 (line in Coconut source)
                            if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                _coconut_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)

                    return empty  #98 (line in Coconut source)

            if not _coconut_match_check_0:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #99 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, Polymorphic):  #99 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_3  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_match_check_0:  #99 (line in Coconut source)
                    v = _coconut_match_set_name_v  #99 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(v, some)  #99 (line in Coconut source)

            if not _coconut_match_check_0:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #100 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, Generalizable):  #100 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_4  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
                if _coconut_match_check_0:  #100 (line in Coconut source)
                    v = _coconut_match_set_name_v  #100 (line in Coconut source)

                    try:  #100 (line in Coconut source)
                        _coconut_tre_check_0 = some is _coconut_recursive_func_0  #100 (line in Coconut source)
                    except _coconut.NameError:  #100 (line in Coconut source)
                        _coconut_tre_check_0 = False  #100 (line in Coconut source)
                    if _coconut_tre_check_0:  #100 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(v.generalize())  #100 (line in Coconut source)
                        continue  #100 (line in Coconut source)
                    else:  #100 (line in Coconut source)
                        return _coconut_tail_call_of(some)(v.generalize())  #100 (line in Coconut source)


            if not _coconut_match_check_0:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
                if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #101 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Nothing):  #101 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_0 = True  #101 (line in Coconut source)
                if _coconut_match_check_0:  #101 (line in Coconut source)

                    return nothing  #101 (line in Coconut source)

            if not _coconut_match_check_0:  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #102 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, Just):  #102 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_7  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
                if _coconut_match_check_0:  #102 (line in Coconut source)
                    v = _coconut_match_set_name_v  #102 (line in Coconut source)

                    raise NonTermination()  #103 (line in Coconut source)

            if not _coconut_match_check_0:  #104 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #104 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_8  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_0 = True  #104 (line in Coconut source)
                if _coconut_match_check_0:  #104 (line in Coconut source)
                    v = _coconut_match_set_name_v  #104 (line in Coconut source)
                    if _is_monad_plus(v):  #104 (line in Coconut source)

                        return _coconut_tail_call_of((bind))(v, (lambda x: (fmap)(lambda xs: [x,] + xs, many(v))))  #104 (line in Coconut source)
                    else:  #104 (line in Coconut source)
                        _coconut_match_check_0 = False  #104 (line in Coconut source)

            if not _coconut_match_check_0:  #105 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #105 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_9  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
                if _coconut_match_check_0:  #105 (line in Coconut source)
                    v = _coconut_match_set_name_v  #105 (line in Coconut source)
                    if (isinstance)(v, (list, tuple)) and not v:  #105 (line in Coconut source)

                        return v  #105 (line in Coconut source)
                    else:  #105 (line in Coconut source)
                        _coconut_match_check_0 = False  #105 (line in Coconut source)

            if not _coconut_match_check_0:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
                if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)

                    raise NonTermination()  #107 (line in Coconut source)



            if _coconut_match_check_0 is False:  #87 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def some:', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
            return None  #87 (line in Coconut source)

    _coconut_recursive_func_0 = some  #87 (line in Coconut source)



if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def many(v: T.Any) -> T.Any:  #110 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (parsers have one),
    --  and otherwise any monad with <|> runs v until it fails, so
    --  many(readTQueue(q)) empties an STM queue. many(Nothing) is Just([]),
    --  many([]) is [[]], and other Maybes and lists would never finish (as
    --  in Haskell), so they raise NonTermination
    """  #110 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        _coconut_case_v_6 = v  #120 (line in Coconut source)
        if (defines)(_coconut_case_v_6, "__many__"):  #120 (line in Coconut source)
            return method(_coconut_case_v_6, "__many__")()  #120 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Empty, _coconut.typing.cast(Empty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_5):  #121 (line in Coconut source)
            return pure([])  #121 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #122 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_6):  #122 (line in Coconut source)
            _coconut_case_v_7 = _coconut_sentinel  #122 (line in Coconut source)
            return Deferred(_coconut_case_v_7, many)  #122 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #123 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_7):  #123 (line in Coconut source)
            _coconut_case_v_8 = _coconut_sentinel  #123 (line in Coconut source)
            return many(_coconut_case_v_8.generalize())  #123 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_8):  #124 (line in Coconut source)
            return Just([])  #124 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Just, _coconut.typing.cast(Just, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #125 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_9):  #125 (line in Coconut source)
            _coconut_case_v_9 = _coconut_sentinel  #125 (line in Coconut source)
            raise NonTermination()  #126 (line in Coconut source)
        _coconut_case_v_10 = _coconut_sentinel  #127 (line in Coconut source)
        if _is_monad_plus(_coconut_case_v_10):  #127 (line in Coconut source)
            return _run_until_failure(_coconut_case_v_10)  #127 (line in Coconut source)
        _coconut_case_v_11 = _coconut_sentinel  #128 (line in Coconut source)
        if (isinstance)(_coconut_case_v_11, (list, tuple)) and not _coconut_case_v_11:  #128 (line in Coconut source)
            return type(_coconut_case_v_11)(([],))  #128 (line in Coconut source)
        raise NonTermination()  #130 (line in Coconut source)


else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'T.Any', "return": 'T.Any'})  #118 (line in Coconut source)
    def many(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (parsers have one),
    --  and otherwise any monad with <|> runs v until it fails, so
    --  many(readTQueue(q)) empties an STM queue. many(Nothing) is Just([]),
    --  many([]) is [[]], and other Maybes and lists would never finish (as
    --  in Haskell), so they raise NonTermination
    """  #110 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #110 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #110 (line in Coconut source)
        while True:  #110 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #110 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
            if not _coconut_match_check_1:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #120 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_10  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_1 = True  #120 (line in Coconut source)
                if _coconut_match_check_1:  #120 (line in Coconut source)
                    v = _coconut_match_set_name_v  #120 (line in Coconut source)
                    if (defines)(v, "__many__"):  #120 (line in Coconut source)

                        return _coconut_tail_call_of(method(v, "__many__"))()  #120 (line in Coconut source)
                    else:  #120 (line in Coconut source)
                        _coconut_match_check_1 = False  #120 (line in Coconut source)

            if not _coconut_match_check_1:  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
                if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #121 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Empty):  #121 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #121 (line in Coconut source)
                            if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                _coconut_match_check_1 = True  #121 (line in Coconut source)
                if _coconut_match_check_1:  #121 (line in Coconut source)

                    return _coconut_tail_call_of(pure)([])  #121 (line in Coconut source)

            if not _coconut_match_check_1:  #122 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #122 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, Polymorphic):  #122 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_13  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
                if _coconut_match_check_1:  #122 (line in Coconut source)
                    v = _coconut_match_set_name_v  #122 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(v, many)  #122 (line in Coconut source)

            if not _coconut_match_check_1:  #123 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #123 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, Generalizable):  #123 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_14  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_1 = True  #123 (line in Coconut source)
                if _coconut_match_check_1:  #123 (line in Coconut source)
                    v = _coconut_match_set_name_v  #123 (line in Coconut source)

                    try:  #123 (line in Coconut source)
                        _coconut_tre_check_0 = many is _coconut_recursive_func_1  #123 (line in Coconut source)
                    except _coconut.NameError:  #123 (line in Coconut source)
                        _coconut_tre_check_0 = False  #123 (line in Coconut source)
                    if _coconut_tre_check_0:  #123 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(v.generalize())  #123 (line in Coconut source)
                        continue  #123 (line in Coconut source)
                    else:  #123 (line in Coconut source)
                        return _coconut_tail_call_of(many)(v.generalize())  #123 (line in Coconut source)


            if not _coconut_match_check_1:  #124 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
                if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #124 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #124 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #124 (line in Coconut source)
                            if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                _coconut_match_check_1 = True  #124 (line in Coconut source)
                if _coconut_match_check_1:  #124 (line in Coconut source)

                    return _coconut_tail_call_of(Just)([])  #124 (line in Coconut source)

            if not _coconut_match_check_1:  #125 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #125 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, Just):  #125 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_17  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_1 = True  #125 (line in Coconut source)
                if _coconut_match_check_1:  #125 (line in Coconut source)
                    v = _coconut_match_set_name_v  #125 (line in Coconut source)

                    raise NonTermination()  #126 (line in Coconut source)

            if not _coconut_match_check_1:  #127 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #127 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_18  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_1 = True  #127 (line in Coconut source)
                if _coconut_match_check_1:  #127 (line in Coconut source)
                    v = _coconut_match_set_name_v  #127 (line in Coconut source)
                    if _is_monad_plus(v):  #127 (line in Coconut source)

                        return _coconut_tail_call_of(_run_until_failure)(v)  #127 (line in Coconut source)
                    else:  #127 (line in Coconut source)
                        _coconut_match_check_1 = False  #127 (line in Coconut source)

            if not _coconut_match_check_1:  #128 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #128 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_19  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_1 = True  #128 (line in Coconut source)
                if _coconut_match_check_1:  #128 (line in Coconut source)
                    v = _coconut_match_set_name_v  #128 (line in Coconut source)
                    if (isinstance)(v, (list, tuple)) and not v:  #128 (line in Coconut source)

                        return _coconut_tail_call_of(type(v))(([],))  #128 (line in Coconut source)
                    else:  #128 (line in Coconut source)
                        _coconut_match_check_1 = False  #128 (line in Coconut source)

            if not _coconut_match_check_1:  #129 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
                if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_1 = True  #129 (line in Coconut source)
                if _coconut_match_check_1:  #129 (line in Coconut source)

                    raise NonTermination()  #130 (line in Coconut source)



            if _coconut_match_check_1 is False:  #110 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def many:', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)
            return None  #110 (line in Coconut source)

    _coconut_recursive_func_1 = many  #110 (line in Coconut source)



if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def _accumulate(acc: T.Any, result: Maybe[T.Any]) -> Either[T.Any, T.List[T.Any]]:  #133 (line in Coconut source)
        """A step of a loopM that collects the results of optional(p)."""  #133 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        if _coconut.isinstance(result, Just):  #136 (line in Coconut source)
            x = _coconut.fields_of(Just)(result)[0]  #136 (line in Coconut source)
            return Left(_push(acc, x))  #136 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_10):  #137 (line in Coconut source)
            return Right(_pushed(acc))  #137 (line in Coconut source)


        raise _coconut.NotImplementedError  #133 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(acc: T.Any, result: Maybe[T.Any]) -> None:  #133 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(result, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #133 (line in Coconut source)
            pass  #133 (line in Coconut source)
        else:  #133 (line in Coconut source)
            _coconut.match_must_be_total(result)  #133 (line in Coconut source)

else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('2 acc, result', {"acc": 'T.Any', "result": 'Maybe[T.Any]', "return": 'Either[T.Any, T.List[T.Any]]'})  #134 (line in Coconut source)
    def _accumulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """A step of a loopM that collects the results of optional(p)."""  #133 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        if not _coconut_match_check_2:  #136 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #136 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Just):  #136 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_2 = True  #136 (line in Coconut source)
            if _coconut_match_check_2:  #136 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #136 (line in Coconut source)
                x = _coconut_match_set_name_x  #136 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_push(acc, x))  #136 (line in Coconut source)

        if not _coconut_match_check_2:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Nothing):  #137 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_2 = True  #137 (line in Coconut source)
            if _coconut_match_check_2:  #137 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #137 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_pushed(acc))  #137 (line in Coconut source)



        if _coconut_match_check_2 is False:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _accumulate:', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)




@_coconut_tco  #140 (line in Coconut source)
def _run_until_failure(v: T.Any) -> T.Any:  #140 (line in Coconut source)
    from prelude.Control.Monad.Extra import loopM  #141 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda acc: (fmap)(_coconut_partial(_accumulate, acc), optional(v)), ())  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_until_failure)  #140 (line in Coconut source)


class WrappedMonad(_coconut.typing.NamedTuple("WrappedMonad", [("unwrapMonad", 'T.Any')])):  #145 (line in Coconut source)
    """
    newtype WrappedMonad m a = WrapMonad {unwrapMonad :: m a}
    -- the Functor, Applicative, and Alternative that a type gets from its
    --  Monad (from __bind__ and __pure__ alone)
    """  #150 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('unwrapMonad',)  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        unwrapMonad: T.Any  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapMonad,) = _coconut.data_field_getters(1)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> WrappedMonad:  #151 (line in Coconut source)
        return WrappedMonad((bind)(self.unwrapMonad, (_coconut_base_compose(func, (pure, 0, False)))))  #151 (line in Coconut source)


    @staticmethod  #153 (line in Coconut source)
    def __pure__(x: T.Any) -> WrappedMonad:  #154 (line in Coconut source)
        return WrappedMonad(pure(x))  #154 (line in Coconut source)


    def __ap__(self, other: WrappedMonad) -> WrappedMonad:  #156 (line in Coconut source)
        return WrappedMonad((bind)(self.unwrapMonad, (lambda f: (bind)(other.unwrapMonad, (_coconut_base_compose(f, (pure, 0, False)))))))  #157 (line in Coconut source)


    def __bind__(self, func: T.Any) -> WrappedMonad:  #159 (line in Coconut source)
        return WrappedMonad((bind)(self.unwrapMonad, (_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.unwrapMonad) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonad")), 0, False)))))  #159 (line in Coconut source)


    @staticmethod  #161 (line in Coconut source)
    def __empty__() -> WrappedMonad:  #162 (line in Coconut source)
        return WrappedMonad(empty)  #162 (line in Coconut source)


    def __alt__(self, other: WrappedMonad) -> WrappedMonad:  #164 (line in Coconut source)
        return WrappedMonad(alt(self.unwrapMonad, other.unwrapMonad))  #164 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapMonad',))  #164 (line in Coconut source)

WrapMonad = WrappedMonad  #167 (line in Coconut source)
unwrapMonad = ((lambda _coconut_obj: _coconut_obj.unwrapMonad) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonad"))  #168 (line in Coconut source)


class WrappedArrow(_coconut.typing.NamedTuple("WrappedArrow", [("unwrapArrow", 'T.Any')])):  #171 (line in Coconut source)
    """
    newtype WrappedArrow a b c = WrapArrow {unwrapArrow :: a b c}
    -- the Functor and Applicative (over its output) of any arrow
    """  #175 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('unwrapArrow',)  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        unwrapArrow: T.Any  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapArrow,) = _coconut.data_field_getters(1)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> WrappedArrow:  #176 (line in Coconut source)
        return WrappedArrow((andThen)(self.unwrapArrow, arr(func)))  #176 (line in Coconut source)


    @staticmethod  #178 (line in Coconut source)
    def __pure__(x: T.Any) -> WrappedArrow:  #179 (line in Coconut source)
        return WrappedArrow(arr(const(x)))  #179 (line in Coconut source)


    def __ap__(self, other: WrappedArrow) -> WrappedArrow:  #181 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #182 (line in Coconut source)
        else:  #182 (line in Coconut source)
            @_coconut_tco  #182 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #182 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
                _coconut_match_check_3 = False  #182 (line in Coconut source)
                if TYPE_CHECKING:  #182 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #182 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #182 (line in Coconut source)
                    f = _coconut_sentinel  #182 (line in Coconut source)
                    x = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #182 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #182 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
                if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #182 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2):  #182 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_24[0]  #182 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[1]  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_3 = True  #182 (line in Coconut source)
                if _coconut_match_check_3:  #182 (line in Coconut source)
                    f = _coconut_match_set_name_f  #182 (line in Coconut source)
                    x = _coconut_match_set_name_x  #182 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #182 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'WrappedArrow(self.unwrapArrow `fanout` other.unwrapArrow `andThen` arr(def ((f, x)) => f(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #182 (line in Coconut source)
                if _coconut_match_check_3 is False:  #182 (line in Coconut source)
                    raise _coconut_FunctionMatchError('WrappedArrow(self.unwrapArrow `fanout` other.unwrapArrow `andThen` arr(def ((f, x)) => f(x)))', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #182 (line in Coconut source)

        return WrappedArrow((andThen)((fanout)(self.unwrapArrow, other.unwrapArrow), arr(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))))  #182 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapArrow',))  #182 (line in Coconut source)

WrapArrow = WrappedArrow  #185 (line in Coconut source)
unwrapArrow = ((lambda _coconut_obj: _coconut_obj.unwrapArrow) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapArrow"))  #186 (line in Coconut source)


__all__ = [  #189 (line in Coconut source)
    "fmap",  #190 (line in Coconut source)
    "fmapConst",  #191 (line in Coconut source)
    "pure",  #192 (line in Coconut source)
    "ap",  #193 (line in Coconut source)
    "liftA",  #194 (line in Coconut source)
    "liftA2",  #195 (line in Coconut source)
    "liftA3",  #196 (line in Coconut source)
    "seqAr",  #197 (line in Coconut source)
    "seqAl",  #198 (line in Coconut source)
    "apFlipped",  #199 (line in Coconut source)
    "empty",  #200 (line in Coconut source)
    "alt",  #201 (line in Coconut source)
    "optional",  #202 (line in Coconut source)
    "some",  #203 (line in Coconut source)
    "many",  #204 (line in Coconut source)
    "asum",  #205 (line in Coconut source)
    "Const",  #206 (line in Coconut source)
    "getConst",  #207 (line in Coconut source)
    "Identity",  #208 (line in Coconut source)
    "runIdentity",  #209 (line in Coconut source)
    "ZipList",  #210 (line in Coconut source)
    "getZipList",  #211 (line in Coconut source)
    "WrappedMonad",  #212 (line in Coconut source)
    "WrapMonad",  #213 (line in Coconut source)
    "unwrapMonad",  #214 (line in Coconut source)
    "WrappedArrow",  #215 (line in Coconut source)
    "WrapArrow",  #216 (line in Coconut source)
    "unwrapArrow"]  #217 (line in Coconut source)

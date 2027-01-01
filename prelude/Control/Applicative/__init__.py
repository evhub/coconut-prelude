#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa80d366a

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.foldable import is_finite  #7 (line in Coconut source)
from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.classes import Generalizable  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import fmapConst  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import ap  #9 (line in Coconut source)
from prelude.base.classes import liftA  #9 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftA3  #9 (line in Coconut source)
from prelude.base.classes import seqAr  #9 (line in Coconut source)
from prelude.base.classes import seqAl  #9 (line in Coconut source)
from prelude.base.classes import apFlipped  #9 (line in Coconut source)
from prelude.base.classes import empty  #9 (line in Coconut source)
from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import optional  #9 (line in Coconut source)
from prelude.base.classes import Polymorphic  #26 (line in Coconut source)
from prelude.base.classes import Deferred  #26 (line in Coconut source)
from prelude.base.classes import Empty  #26 (line in Coconut source)
from prelude.base.foldable import _push  #27 (line in Coconut source)
from prelude.base.foldable import _pushed  #27 (line in Coconut source)
from prelude.base.foldable import asum  #27 (line in Coconut source)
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
from prelude.Data.Functor.Const import Const  #41 (line in Coconut source)
from prelude.Data.Functor.Const import getConst  #41 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #42 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #42 (line in Coconut source)


class ZipList(_coconut.NamedTuple("ZipList", [("getZipList", '_coconut.typing.Iterable[T.Any]')]), Wrapper):  #45 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        getZipList: _coconut.typing.Iterable[T.Any]  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getZipList,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #45 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #45 (line in Coconut source)
        __iter_getitem__ = None  #45 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> ZipList:  #53 (line in Coconut source)
        return ZipList(  #53 (line in Coconut source)
            _to_list_if_sized(self.getZipList, map(func, self.getZipList)))  #54 (line in Coconut source)


    @classmethod  #57 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> ZipList:  #58 (line in Coconut source)
        return ZipList(cycle((x,)))  #58 (line in Coconut source)


    def __ap__(self, other: ZipList) -> ZipList:  #60 (line in Coconut source)
        return ZipList(  #61 (line in Coconut source)
            _to_list_if_sized(  #62 (line in Coconut source)
                self.getZipList if is_finite(self.getZipList) else other.getZipList,  #63 (line in Coconut source)
                map(lambda f, x: f(x), self.getZipList, other.getZipList)))  #64 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __mappend__(self, other: ZipList) -> ZipList:  #68 (line in Coconut source)
        from prelude.base.classes import mappend  #69 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #70 (line in Coconut source)


    def __alt__(self, other: ZipList) -> ZipList:  #72 (line in Coconut source)
        _coconut_where_xs_0 = list(self.getZipList)  #75 (line in Coconut source)

        return ZipList(  #72 (line in Coconut source)
            _coconut_where_xs_0 + list(_coconut_iter_getitem(other.getZipList, _coconut.slice(len(_coconut_where_xs_0), None))))  #73 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    def __empty__() -> ZipList:  #78 (line in Coconut source)
        return ZipList([])  #78 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #80 (line in Coconut source)
        return self.getZipList  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #82 (line in Coconut source)
        from prelude.base.foldable import traverse  #83 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(ZipList, traverse(func, list(self.getZipList)))  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getZipList',))  #84 (line in Coconut source)

def _to_list_if_sized(example: _coconut.typing.Iterable[T.Any], items: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #87 (line in Coconut source)
    return list(items) if is_finite(example) else items  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_list_if_sized)  #87 (line in Coconut source)


getZipList = ((lambda _coconut_obj: _coconut_obj.getZipList) if TYPE_CHECKING else _coconut.operator.attrgetter("getZipList"))  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _is_monad_plus(v: T.Any) -> bool:  #94 (line in Coconut source)
    # (<|> goes through a transformer that doesn't define its own)
    if TYPE_CHECKING:  #96 (line in Coconut source)
        return (defines)(v, "__bind__") and ((defines)(v, "__alt__") or (defines)(v, "__controlT__"))  #96 (line in Coconut source)
    else:  #96 (line in Coconut source)
        _coconut_tail_operand_0 = (defines)(v, "__bind__")  #96 (line in Coconut source)
        if not _coconut_tail_operand_0:  #96 (line in Coconut source)
            return _coconut_tail_operand_0  #96 (line in Coconut source)
        _coconut_tail_operand_0 = (defines)(v, "__alt__")  #96 (line in Coconut source)
        if _coconut_tail_operand_0:  #96 (line in Coconut source)
            return _coconut_tail_operand_0  #96 (line in Coconut source)
        return _coconut_tail_call_of((defines))(v, "__controlT__")  #96 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_monad_plus)  #94 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def some(v: T.Any) -> T.Any:  #99 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (parsers have one),
    --  and otherwise it's v and then many(v). Nothing and empty lists give
    --  themselves, and other Maybes and lists would never finish (as in
    --  Haskell, where only a lazy type gets an answer), so they raise
    --  NonTermination
    """  #99 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_v_0 = v  #109 (line in Coconut source)
        if (defines)(_coconut_case_v_0, "__some__"):  #109 (line in Coconut source)
            return method(_coconut_case_v_0, "__some__")()  #109 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Empty, _coconut.typing.cast(Empty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_0):  #110 (line in Coconut source)
            return empty  #110 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_1):  #111 (line in Coconut source)
            _coconut_case_v_1 = _coconut_sentinel  #111 (line in Coconut source)
            return Deferred(_coconut_case_v_1, some)  #111 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #112 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_2):  #112 (line in Coconut source)
            _coconut_case_v_2 = _coconut_sentinel  #112 (line in Coconut source)
            return some(_coconut_case_v_2.generalize())  #112 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #113 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_3):  #113 (line in Coconut source)
            return nothing  #113 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Just, _coconut.typing.cast(Just, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #114 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_4):  #114 (line in Coconut source)
            _coconut_case_v_3 = _coconut_sentinel  #114 (line in Coconut source)
            raise NonTermination()  #115 (line in Coconut source)
        _coconut_case_v_4 = _coconut_sentinel  #116 (line in Coconut source)
        if _is_monad_plus(_coconut_case_v_4):  #116 (line in Coconut source)
            return (bind)(_coconut_case_v_4, (lambda x: (fmap)(lambda xs: [x,] + xs, many(_coconut_case_v_4))))  #116 (line in Coconut source)
        _coconut_case_v_5 = _coconut_sentinel  #117 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_v_5, (list, tuple)) and not _coconut_case_v_5:  #117 (line in Coconut source)
            return _coconut_case_v_5  #117 (line in Coconut source)
        raise NonTermination()  #119 (line in Coconut source)


else:  #99 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'T.Any', "return": 'T.Any'})  #99 (line in Coconut source)
    def some(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)
        """
    some :: Alternative f => f a -> f [a]
    -- one or more: a type's __some__ method defines it (parsers have one),
    --  and otherwise it's v and then many(v). Nothing and empty lists give
    --  themselves, and other Maybes and lists would never finish (as in
    --  Haskell, where only a lazy type gets an answer), so they raise
    --  NonTermination
    """  #99 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #99 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #99 (line in Coconut source)
        while True:  #99 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #99 (line in Coconut source)
            if not _coconut_match_check_0:  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #109 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_0  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)
                    v = _coconut_match_set_name_v  #109 (line in Coconut source)
                    if (defines)(v, "__some__"):  #109 (line in Coconut source)

                        return _coconut_tail_call_of(method(v, "__some__"))()  #109 (line in Coconut source)
                    else:  #109 (line in Coconut source)
                        _coconut_match_check_0 = False  #109 (line in Coconut source)

            if not _coconut_match_check_0:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
                if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Empty if TYPE_CHECKING or _coconut_type(Empty) is _coconut_type else _coconut_checkable(Empty)):  #110 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_0 = True  #110 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #110 (line in Coconut source)
                            _coconut_match_check_0 = None  #110 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Empty, 'Empty', 0, ())  #110 (line in Coconut source)
                if _coconut_match_check_0:  #110 (line in Coconut source)

                    return empty  #110 (line in Coconut source)

            if not _coconut_match_check_0:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #111 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, Polymorphic):  #111 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_3  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_match_check_0:  #111 (line in Coconut source)
                    v = _coconut_match_set_name_v  #111 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(v, some)  #111 (line in Coconut source)

            if not _coconut_match_check_0:  #112 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #112 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, Generalizable):  #112 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_4  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
                if _coconut_match_check_0:  #112 (line in Coconut source)
                    v = _coconut_match_set_name_v  #112 (line in Coconut source)

                    try:  #112 (line in Coconut source)
                        _coconut_tre_check_0 = some is _coconut_recursive_func_0  #112 (line in Coconut source)
                    except _coconut.NameError:  #112 (line in Coconut source)
                        _coconut_tre_check_0 = False  #112 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #112 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(v.generalize())  #112 (line in Coconut source)
                        continue  #112 (line in Coconut source)
                    else:  #112 (line in Coconut source)
                        return _coconut_tail_call_of(some)(v.generalize())  #112 (line in Coconut source)


            if not _coconut_match_check_0:  #113 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #113 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_0 = True  #113 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #113 (line in Coconut source)
                            _coconut_match_check_0 = None  #113 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, Nothing, 'Nothing', 0, ())  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)

                    return nothing  #113 (line in Coconut source)

            if not _coconut_match_check_0:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #114 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, Just):  #114 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_7  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    v = _coconut_match_set_name_v  #114 (line in Coconut source)

                    raise NonTermination()  #115 (line in Coconut source)

            if not _coconut_match_check_0:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #116 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_8  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_0 = True  #116 (line in Coconut source)
                if _coconut_match_check_0:  #116 (line in Coconut source)
                    v = _coconut_match_set_name_v  #116 (line in Coconut source)
                    if _is_monad_plus(v):  #116 (line in Coconut source)

                        return _coconut_tail_call_of((bind))(v, (lambda x: (fmap)(lambda xs: [x,] + xs, many(v))))  #116 (line in Coconut source)
                    else:  #116 (line in Coconut source)
                        _coconut_match_check_0 = False  #116 (line in Coconut source)

            if not _coconut_match_check_0:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #117 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_9  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_0 = True  #117 (line in Coconut source)
                if _coconut_match_check_0:  #117 (line in Coconut source)
                    v = _coconut_match_set_name_v  #117 (line in Coconut source)
                    if (_coconut.isinstance)(v, (list, tuple)) and not v:  #117 (line in Coconut source)

                        return v  #117 (line in Coconut source)
                    else:  #117 (line in Coconut source)
                        _coconut_match_check_0 = False  #117 (line in Coconut source)

            if not _coconut_match_check_0:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_0 = True  #118 (line in Coconut source)
                if _coconut_match_check_0:  #118 (line in Coconut source)

                    raise NonTermination()  #119 (line in Coconut source)



            if not _coconut_match_check_0:  #99 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def some', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #99 (line in Coconut source)
            return None  #99 (line in Coconut source)

    _coconut_recursive_func_0 = some  #99 (line in Coconut source)



if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def many(v: T.Any) -> T.Any:  #122 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (parsers have one),
    --  and otherwise any monad with <|> runs v until it fails, so
    --  many(readTQueue(q)) empties an STM queue. many(Nothing) is Just([]),
    --  many([]) is [[]], and other Maybes and lists would never finish (as
    --  in Haskell), so they raise NonTermination
    """  #122 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        _coconut_case_v_6 = v  #132 (line in Coconut source)
        if (defines)(_coconut_case_v_6, "__many__"):  #132 (line in Coconut source)
            return method(_coconut_case_v_6, "__many__")()  #132 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Empty, _coconut.typing.cast(Empty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #133 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_5):  #133 (line in Coconut source)
            return pure([])  #133 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #134 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_6):  #134 (line in Coconut source)
            _coconut_case_v_7 = _coconut_sentinel  #134 (line in Coconut source)
            return Deferred(_coconut_case_v_7, many)  #134 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #135 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_7):  #135 (line in Coconut source)
            _coconut_case_v_8 = _coconut_sentinel  #135 (line in Coconut source)
            return many(_coconut_case_v_8.generalize())  #135 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #136 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_8):  #136 (line in Coconut source)
            return Just([])  #136 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Just, _coconut.typing.cast(Just, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_9):  #137 (line in Coconut source)
            _coconut_case_v_9 = _coconut_sentinel  #137 (line in Coconut source)
            raise NonTermination()  #138 (line in Coconut source)
        _coconut_case_v_10 = _coconut_sentinel  #139 (line in Coconut source)
        if _is_monad_plus(_coconut_case_v_10):  #139 (line in Coconut source)
            return _run_until_failure(_coconut_case_v_10)  #139 (line in Coconut source)
        _coconut_case_v_11 = _coconut_sentinel  #140 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_v_11, (list, tuple)) and not _coconut_case_v_11:  #140 (line in Coconut source)
            return type(_coconut_case_v_11)(([],))  #140 (line in Coconut source)
        raise NonTermination()  #142 (line in Coconut source)


else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'T.Any', "return": 'T.Any'})  #122 (line in Coconut source)
    def many(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        """
    many :: Alternative f => f a -> f [a]
    -- zero or more: a type's __many__ method defines it (parsers have one),
    --  and otherwise any monad with <|> runs v until it fails, so
    --  many(readTQueue(q)) empties an STM queue. many(Nothing) is Just([]),
    --  many([]) is [[]], and other Maybes and lists would never finish (as
    --  in Haskell), so they raise NonTermination
    """  #122 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #122 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #122 (line in Coconut source)
        while True:  #122 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #122 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
            if not _coconut_match_check_1:  #132 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #132 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_10  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_1 = True  #132 (line in Coconut source)
                if _coconut_match_check_1:  #132 (line in Coconut source)
                    v = _coconut_match_set_name_v  #132 (line in Coconut source)
                    if (defines)(v, "__many__"):  #132 (line in Coconut source)

                        return _coconut_tail_call_of(method(v, "__many__"))()  #132 (line in Coconut source)
                    else:  #132 (line in Coconut source)
                        _coconut_match_check_1 = False  #132 (line in Coconut source)

            if not _coconut_match_check_1:  #133 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
                if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #133 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Empty if TYPE_CHECKING or _coconut_type(Empty) is _coconut_type else _coconut_checkable(Empty)):  #133 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_1 = True  #133 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #133 (line in Coconut source)
                            _coconut_match_check_1 = None  #133 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_11, Empty, 'Empty', 0, ())  #133 (line in Coconut source)
                if _coconut_match_check_1:  #133 (line in Coconut source)

                    return _coconut_tail_call_of(pure)([])  #133 (line in Coconut source)

            if not _coconut_match_check_1:  #134 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #134 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, Polymorphic):  #134 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_13  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_1 = True  #134 (line in Coconut source)
                if _coconut_match_check_1:  #134 (line in Coconut source)
                    v = _coconut_match_set_name_v  #134 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(v, many)  #134 (line in Coconut source)

            if not _coconut_match_check_1:  #135 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #135 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, Generalizable):  #135 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_14  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_1 = True  #135 (line in Coconut source)
                if _coconut_match_check_1:  #135 (line in Coconut source)
                    v = _coconut_match_set_name_v  #135 (line in Coconut source)

                    try:  #135 (line in Coconut source)
                        _coconut_tre_check_0 = many is _coconut_recursive_func_1  #135 (line in Coconut source)
                    except _coconut.NameError:  #135 (line in Coconut source)
                        _coconut_tre_check_0 = False  #135 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #135 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(v.generalize())  #135 (line in Coconut source)
                        continue  #135 (line in Coconut source)
                    else:  #135 (line in Coconut source)
                        return _coconut_tail_call_of(many)(v.generalize())  #135 (line in Coconut source)


            if not _coconut_match_check_1:  #136 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
                if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #136 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #136 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #136 (line in Coconut source)
                            if not _coconut_match_kwargs:  #136 (line in Coconut source)
                                _coconut_match_check_1 = True  #136 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #136 (line in Coconut source)
                            _coconut_match_check_1 = None  #136 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #136 (line in Coconut source)
                if _coconut_match_check_1:  #136 (line in Coconut source)

                    return _coconut_tail_call_of(Just)([])  #136 (line in Coconut source)

            if not _coconut_match_check_1:  #137 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #137 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, Just):  #137 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_17  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_1 = True  #137 (line in Coconut source)
                if _coconut_match_check_1:  #137 (line in Coconut source)
                    v = _coconut_match_set_name_v  #137 (line in Coconut source)

                    raise NonTermination()  #138 (line in Coconut source)

            if not _coconut_match_check_1:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #139 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_18  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_1 = True  #139 (line in Coconut source)
                if _coconut_match_check_1:  #139 (line in Coconut source)
                    v = _coconut_match_set_name_v  #139 (line in Coconut source)
                    if _is_monad_plus(v):  #139 (line in Coconut source)

                        return _coconut_tail_call_of(_run_until_failure)(v)  #139 (line in Coconut source)
                    else:  #139 (line in Coconut source)
                        _coconut_match_check_1 = False  #139 (line in Coconut source)

            if not _coconut_match_check_1:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #140 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_19  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_1 = True  #140 (line in Coconut source)
                if _coconut_match_check_1:  #140 (line in Coconut source)
                    v = _coconut_match_set_name_v  #140 (line in Coconut source)
                    if (_coconut.isinstance)(v, (list, tuple)) and not v:  #140 (line in Coconut source)

                        return _coconut_tail_call_of(type(v))(([],))  #140 (line in Coconut source)
                    else:  #140 (line in Coconut source)
                        _coconut_match_check_1 = False  #140 (line in Coconut source)

            if not _coconut_match_check_1:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
                if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                    if not _coconut_match_kwargs:  #141 (line in Coconut source)
                        _coconut_match_check_1 = True  #141 (line in Coconut source)
                if _coconut_match_check_1:  #141 (line in Coconut source)

                    raise NonTermination()  #142 (line in Coconut source)



            if not _coconut_match_check_1:  #122 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def many', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #122 (line in Coconut source)
            return None  #122 (line in Coconut source)

    _coconut_recursive_func_1 = many  #122 (line in Coconut source)



if TYPE_CHECKING:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def _accumulate(acc: T.Any, result: Maybe[T.Any]) -> Either[T.Any, T.List[T.Any]]:  #145 (line in Coconut source)
        """A step of a loopM that collects the results of optional(p)."""  #145 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #145 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(result, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #145 (line in Coconut source)
                pass  #145 (line in Coconut source)
            else:  #145 (line in Coconut source)
                _coconut.match_must_be_total(result)  #145 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #148 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        if _coconut.isinstance(result, Just):  #148 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #148 (line in Coconut source)
            return Left(_push(acc, x))  #148 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #149 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_10):  #149 (line in Coconut source)
            return Right(_pushed(acc))  #149 (line in Coconut source)


        raise _coconut.NotImplementedError  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    @_coconut_match_params('2 acc, result', {"acc": 'T.Any', "result": 'Maybe[T.Any]', "return": 'Either[T.Any, T.List[T.Any]]'})  #145 (line in Coconut source)
    def _accumulate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
        """A step of a loopM that collects the results of optional(p)."""  #145 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        if not _coconut_match_check_2:  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #148 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #148 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #148 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_2 = True  #148 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #148 (line in Coconut source)
                        _coconut_match_check_2 = None  #148 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_20, Just, 'Just', 1, ())  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #148 (line in Coconut source)
                x = _coconut_match_set_name_x  #148 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_push(acc, x))  #148 (line in Coconut source)

        if not _coconut_match_check_2:  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_args[0]  #149 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #149 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_2 = True  #149 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #149 (line in Coconut source)
                        _coconut_match_check_2 = None  #149 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_22, Nothing, 'Nothing', 0, ())  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #149 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_pushed(acc))  #149 (line in Coconut source)



        if not _coconut_match_check_2:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _accumulate', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #145 (line in Coconut source)




@_coconut_tco  #152 (line in Coconut source)
def _run_until_failure(v: T.Any) -> T.Any:  #152 (line in Coconut source)
    from prelude.Control.Monad.Extra import loopM  #153 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(lambda acc: (fmap)(_coconut_partial(_accumulate, acc), optional(v)), ())  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_until_failure)  #152 (line in Coconut source)


class WrappedMonad(_coconut.NamedTuple("WrappedMonad", [("unwrapMonad", 'T.Any')])):  #157 (line in Coconut source)
    """
    newtype WrappedMonad m a = WrapMonad {unwrapMonad :: m a}
    -- the Functor, Applicative, and Alternative that a type gets from its
    --  Monad (from __bind__ and __pure__ alone)
    """  #162 (line in Coconut source)

    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('unwrapMonad',)  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        unwrapMonad: T.Any  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapMonad,) = _coconut.data_field_getters(1)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> WrappedMonad:  #164 (line in Coconut source)
        return WrappedMonad(  #164 (line in Coconut source)
            (bind)(self.unwrapMonad, (_coconut_base_compose(func, (pure, 0, False)))))  #165 (line in Coconut source)


    @staticmethod  #168 (line in Coconut source)
    def __pure__(x: T.Any) -> WrappedMonad:  #169 (line in Coconut source)
        return WrappedMonad(pure(x))  #169 (line in Coconut source)


    def __ap__(self, other: WrappedMonad) -> WrappedMonad:  #171 (line in Coconut source)
        return WrappedMonad(  #172 (line in Coconut source)
            (bind)(self.unwrapMonad, (lambda f: (bind)(other.unwrapMonad, (_coconut_base_compose(f, (pure, 0, False)))))))  #173 (line in Coconut source)


    def __bind__(self, func: T.Any) -> WrappedMonad:  #176 (line in Coconut source)
        return WrappedMonad(  #176 (line in Coconut source)
            (bind)(self.unwrapMonad, (_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.unwrapMonad) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonad")), 0, False)))))  #177 (line in Coconut source)


    @staticmethod  #180 (line in Coconut source)
    def __empty__() -> WrappedMonad:  #181 (line in Coconut source)
        return WrappedMonad(empty)  #181 (line in Coconut source)


    def __alt__(self, other: WrappedMonad) -> WrappedMonad:  #183 (line in Coconut source)
        return WrappedMonad(  #183 (line in Coconut source)
            alt(self.unwrapMonad, other.unwrapMonad))  #184 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapMonad',))  #183 (line in Coconut source)

WrapMonad = WrappedMonad  #188 (line in Coconut source)
unwrapMonad = ((lambda _coconut_obj: _coconut_obj.unwrapMonad) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonad"))  #189 (line in Coconut source)


class WrappedArrow(_coconut.NamedTuple("WrappedArrow", [("unwrapArrow", 'T.Any')])):  #192 (line in Coconut source)
    """
    newtype WrappedArrow a b c = WrapArrow {unwrapArrow :: a b c}
    -- the Functor and Applicative (over its output) of any arrow
    """  #196 (line in Coconut source)

    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ('unwrapArrow',)  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        unwrapArrow: T.Any  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapArrow,) = _coconut.data_field_getters(1)  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> WrappedArrow:  #198 (line in Coconut source)
        return WrappedArrow(  #198 (line in Coconut source)
            (andThen)(self.unwrapArrow, arr(func)))  #199 (line in Coconut source)


    @staticmethod  #202 (line in Coconut source)
    def __pure__(x: T.Any) -> WrappedArrow:  #203 (line in Coconut source)
        return WrappedArrow(arr(const(x)))  #203 (line in Coconut source)


    def __ap__(self, other: WrappedArrow) -> WrappedArrow:  #205 (line in Coconut source)
        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #209 (line in Coconut source)
        else:  #206 (line in Coconut source)
            @_coconut_tco  #206 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #206 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)
                if TYPE_CHECKING:  #206 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #206 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #206 (line in Coconut source)
                    f = _coconut_sentinel  #206 (line in Coconut source)
                    x = _coconut_sentinel  #206 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #206 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #206 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #206 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #206 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2)):  #206 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_24[0]  #206 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24[1]  #206 (line in Coconut source)
                if _coconut_match_kwargs:  #206 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)
                f = _coconut_match_set_name_f  #206 (line in Coconut source)
                x = _coconut_match_set_name_x  #206 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #206 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((f, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #209 (line in Coconut source)

        return WrappedArrow(  #206 (line in Coconut source)
            (andThen)(  #209 (line in Coconut source)
            (fanout)(  #208 (line in Coconut source)
            self.unwrapArrow,  #207 (line in Coconut source)
            other.unwrapArrow),  #208 (line in Coconut source)
            arr(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))))  #209 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapArrow',))  #206 (line in Coconut source)

WrapArrow = WrappedArrow  #213 (line in Coconut source)
unwrapArrow = ((lambda _coconut_obj: _coconut_obj.unwrapArrow) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapArrow"))  #214 (line in Coconut source)


__all__ = [  #217 (line in Coconut source)
    "fmap",  #218 (line in Coconut source)
    "fmapConst",  #219 (line in Coconut source)
    "pure",  #220 (line in Coconut source)
    "ap",  #221 (line in Coconut source)
    "liftA",  #222 (line in Coconut source)
    "liftA2",  #223 (line in Coconut source)
    "liftA3",  #224 (line in Coconut source)
    "seqAr",  #225 (line in Coconut source)
    "seqAl",  #226 (line in Coconut source)
    "apFlipped",  #227 (line in Coconut source)
    "empty",  #228 (line in Coconut source)
    "alt",  #229 (line in Coconut source)
    "optional",  #230 (line in Coconut source)
    "some",  #231 (line in Coconut source)
    "many",  #232 (line in Coconut source)
    "asum",  #233 (line in Coconut source)
    "Const",  #234 (line in Coconut source)
    "getConst",  #235 (line in Coconut source)
    "Identity",  #236 (line in Coconut source)
    "runIdentity",  #237 (line in Coconut source)
    "ZipList",  #238 (line in Coconut source)
    "getZipList",  #239 (line in Coconut source)
    "WrappedMonad",  #240 (line in Coconut source)
    "WrapMonad",  #241 (line in Coconut source)
    "unwrapMonad",  #242 (line in Coconut source)
    "WrappedArrow",  #243 (line in Coconut source)
    "WrapArrow",  #244 (line in Coconut source)
    "unwrapArrow"]  #245 (line in Coconut source)

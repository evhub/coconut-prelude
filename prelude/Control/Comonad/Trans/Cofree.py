#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x72b5056d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Control/Comonad/Trans/Cofree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Comonad.Trans.Cofree (the free package): the cofree comonad transformer,
a Cofree where each node is inside another comonad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.foldable import toList  #9 (line in Coconut source)
from prelude.base.foldable import traverse  #9 (line in Coconut source)
from prelude.Control.Comonad import extend  #10 (line in Coconut source)
from prelude.Control.Comonad import extract  #10 (line in Coconut source)
from prelude.Control.Comonad.Cofree import LazyTail  #11 (line in Coconut source)
from prelude.Control.Comonad.Cofree import unwrap  #11 (line in Coconut source)
from prelude.Control.Comonad.Trans.Class import cohoist  #12 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
class CofreeF(LazyTail[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
    """
    data CofreeF f a b = a :< f b
    -- the base functor of Cofree: CofreeF(head, tail), or
    --  CofreeF.lazy(head, () => tail)
    """  #21 (line in Coconut source)

    @_coconut_tco  #23 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> CofreeF[_coconut_typevar_A_0]:  #23 (line in Coconut source)
        return _coconut_tail_call_of(CofreeF.lazy)(  #23 (line in Coconut source)
            self.head, lambda: fmap(func, self.tail))  #24 (line in Coconut source)


    @_coconut_tco  #27 (line in Coconut source)
    def __bimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> CofreeF[T.Any]:  #27 (line in Coconut source)
        return _coconut_tail_call_of(CofreeF.lazy)(f(self.head), lambda: fmap(g, self.tail))  #28 (line in Coconut source)


    def __toList__(self) -> T.Iterator[T.Any]:  #30 (line in Coconut source)
        return iter(toList(self.tail))  #30 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #32 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(_coconut_partial(  #32 (line in Coconut source)
            CofreeF, self.head), traverse(func, self.tail))  #33 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #32 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #32 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)

def headF(w: CofreeF[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #37 (line in Coconut source)
    """
    headF :: CofreeF f a b -> a
    """  #40 (line in Coconut source)
    return w.head  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headF)  #37 (line in Coconut source)


def tailF(w: CofreeF[T.Any]) -> T.Any:  #44 (line in Coconut source)
    """
    tailF :: CofreeF f a b -> f b
    """  #47 (line in Coconut source)
    return w.tail  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailF)  #44 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    class _coconut_data_fields_CofreeT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #51 (line in Coconut source)
        __match_args__ = ('runCofreeT',)  #51 (line in Coconut source)
        def __new__(cls, runCofreeT: 'T.Any') -> 'CofreeT[_coconut.typing.Any]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def runCofreeT(self) -> 'T.Any':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    class _coconut_data_fields_CofreeT(_coconut.NamedTuple("CofreeT", [("runCofreeT", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #51 (line in Coconut source)
        __slots__ = ()  #51 (line in Coconut source)
class CofreeT(_coconut_data_fields_CofreeT[_coconut_typevar_A_2], Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #51 (line in Coconut source)
    """
    newtype CofreeT f w a = CofreeT {runCofreeT :: w (CofreeF f a (CofreeT f w a))}
    -- a Comonad, a ComonadTrans, and a Monad if f is an Alternative
    """  #55 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('runCofreeT',)  #51 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        runCofreeT: T.Any  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCofreeT,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #51 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #51 (line in Coconut source)
        __iter_getitem__ = None  #51 (line in Coconut source)

    @staticmethod  #56 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> CofreeT[_coconut_typevar_B_0]:  #57 (line in Coconut source)
        return CofreeT(pure(CofreeF(x, empty)))  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    def __lift__(m: T.Any) -> CofreeT[T.Any]:  #60 (line in Coconut source)
        return CofreeT(fmap(lambda x: CofreeF(x, empty), m))  #60 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1]) -> CofreeT[_coconut_typevar_B_1]:  #62 (line in Coconut source)
        return CofreeT(fmap(lambda w: w.__bimap__(func, _coconut_partial(fmap, func)), self.runCofreeT))  #63 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2],  #65 (line in Coconut source)
        CofreeT[_coconut_typevar_B_2]]) -> CofreeT[_coconut_typevar_B_2]:  #68 (line in Coconut source)
        return CofreeT((bind)(self.runCofreeT,  #68 (line in Coconut source)
            (lambda w: (bind)(func(w.head).runCofreeT,  #69 (line in Coconut source)
                (lambda v: pure(  #70 (line in Coconut source)
                    CofreeF.lazy(  #71 (line in Coconut source)
                        v.head, lambda: alt(v.tail, fmap(lambda rest: rest.__bind__(func), w.tail)))))))))  #72 (line in Coconut source)


    def __extract__(self) -> _coconut_typevar_A_2:  #78 (line in Coconut source)
        return extract(self.runCofreeT).head  #78 (line in Coconut source)


    def __extend__(  #80 (line in Coconut source)
        self, func:  #86 (line in Coconut source)
        _coconut.typing.Callable[[CofreeT[_coconut_typevar_A_2]], _coconut_typevar_B_3]) -> CofreeT[_coconut_typevar_B_3]:  #80 (line in Coconut source)
        return CofreeT(extend((  #80 (line in Coconut source)
                lambda w: CofreeF.lazy(  #82 (line in Coconut source)
                    func(CofreeT(w)), lambda: fmap(_coconut_partial(extend, func), extract(w).tail))),  #83 (line in Coconut source)
            self.runCofreeT))  #86 (line in Coconut source)


    def __unwrap__(self) -> T.Any:  #89 (line in Coconut source)
        return extract(self.runCofreeT).tail  #89 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def __lower__(self) -> T.Any:  #91 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(headF, self.runCofreeT)  #91 (line in Coconut source)


    def __cohoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> CofreeT[_coconut_typevar_A_2]:  #93 (line in Coconut source)
        return CofreeT(fmap(lambda w: w.__fmap__(_coconut_partial(cohoist, nat)), nat(self.runCofreeT)))  #94 (line in Coconut source)


    def __toList__(self) -> T.Iterator[_coconut_typevar_A_2]:  #96 (line in Coconut source)
        return iter(  #97 (line in Coconut source)
            flatten(  #98 (line in Coconut source)
                (_coconut_chain(_coconut.next(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (w.head,), lambda: flatten(map(toList, w.__toList__())))) for w in (w,)))  #99 (line in Coconut source)
                for w in toList(self.runCofreeT))))  #100 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __traverse__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any]) -> T.Any:  #104 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(CofreeT, traverse(  #104 (line in Coconut source)
            (lambda w: liftA2(CofreeF, func(w.head), traverse(_coconut_partial(traverse, func), w.tail))),  #105 (line in Coconut source)
            self.runCofreeT))  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=  #104 (line in Coconut source)
        ('runCofreeT',))  #106 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #110 (line in Coconut source)

def cofree(step: CofreeF[_coconut_typevar_A_3]) -> CofreeT[_coconut_typevar_A_3]:  #110 (line in Coconut source)
    """
    cofree :: CofreeF f a (Cofree f a) -> Cofree f a
    -- a CofreeT over Identity (which is Haskell's Cofree, from this module)
    """  #114 (line in Coconut source)
    return CofreeT(Identity(step))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cofree)  #110 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #118 (line in Coconut source)

def runCofree(w: CofreeT[_coconut_typevar_A_4]) -> CofreeF[_coconut_typevar_A_4]:  #118 (line in Coconut source)
    """
    runCofree :: Cofree f a -> CofreeF f a (Cofree f a)
    """  #121 (line in Coconut source)
    return w.runCofreeT.runIdentity  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCofree)  #118 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #125 (line in Coconut source)

def transCofreeT(nat: _coconut.typing.Callable[[T.Any], T.Any], w: CofreeT[_coconut_typevar_A_5]) -> CofreeT[_coconut_typevar_A_5]:  #125 (line in Coconut source)
    """
    transCofreeT :: (Functor g, Comonad w) => (forall x. f x -> g x) -> CofreeT f w a -> CofreeT g w a
    -- applies nat to every tail
    """  #129 (line in Coconut source)
    return CofreeT(  #130 (line in Coconut source)
        fmap(  #131 (line in Coconut source)
            lambda v: CofreeF.lazy(v.head, lambda: fmap(_coconut_partial(transCofreeT, nat), nat(v.tail))),  #132 (line in Coconut source)
            w.runCofreeT))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transCofreeT)  #125 (line in Coconut source)


def coiterT(func: _coconut.typing.Callable[[T.Any], T.Any], w: T.Any) -> CofreeT[T.Any]:  #138 (line in Coconut source)
    """
    coiterT :: (Functor f, Comonad w) => (w a -> f (w a)) -> w a -> CofreeT f w a
    """  #141 (line in Coconut source)
    return CofreeT(  #142 (line in Coconut source)
        extend((lambda v: CofreeF.lazy(extract(v), lambda: fmap(_coconut_partial(coiterT, func), func(v)))), w))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coiterT)  #138 (line in Coconut source)


__all__ = [  #147 (line in Coconut source)
    "unwrap",  #148 (line in Coconut source)
    "CofreeF",  #149 (line in Coconut source)
    "headF",  #150 (line in Coconut source)
    "tailF",  #151 (line in Coconut source)
    "CofreeT",  #152 (line in Coconut source)
    "cofree",  #153 (line in Coconut source)
    "runCofree",  #154 (line in Coconut source)
    "transCofreeT",  #155 (line in Coconut source)
    "coiterT"]  #156 (line in Coconut source)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9d8a0897

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Test/QuickCheck/Monadic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.QuickCheck.Monadic: properties of monadic code (the QuickCheck
package). A PropertyM mixes actions of the monad being tested (run) with
random values (pick), preconditions (pre), and assertions (assert_):

    def prop_ref() -> Property =
        monadicIO(check()) where:
            @do
            async def check():
                x = await pick(arbitrary(int))
                ref = await run(newIORef(x))
                await run(modifyIORef(ref, (.+1)))
                y = await run(readIORef(ref))
                return assert_(y == x + 1)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import asActionOf  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.io import unIO  #21 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #22 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #23 (line in Coconut source)
from prelude.Test.QuickCheck import Property  #23 (line in Coconut source)
from prelude.Test.QuickCheck import property  #23 (line in Coconut source)
from prelude.Test.QuickCheck import counterexample  #23 (line in Coconut source)
from prelude.Test.QuickCheck import _bool_rose as _outcome_rose  #23 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #23 (line in Coconut source)
from prelude.Test.QuickCheck import ioProperty  #23 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_PropertyM(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], Gen[T.Any]]], Gen[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('unPropertyM',)  #34 (line in Coconut source)
        def __new__(cls, unPropertyM: '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], Gen[T.Any]]], Gen[T.Any]]'):  #34 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def unPropertyM(self) -> '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], Gen[T.Any]]], Gen[T.Any]]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_PropertyM(_coconut.NamedTuple("PropertyM", [("unPropertyM", '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], Gen[T.Any]]], Gen[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class PropertyM(_coconut_data_fields_PropertyM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
    """
    newtype PropertyM m a = MkPropertyM {unPropertyM :: (a -> Gen (m Property)) -> Gen (m Property)}
    """  #37 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('unPropertyM',)  #34 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        unPropertyM: _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_0], Gen[T.Any]]], Gen[T.Any]]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unPropertyM,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #34 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #34 (line in Coconut source)
        __iter_getitem__ = None  #34 (line in Coconut source)

    @staticmethod  #38 (line in Coconut source)
    def __pure__(x: T.Any) -> PropertyM[T.Any]:  #39 (line in Coconut source)
        return PropertyM(lambda k: k(x))  #39 (line in Coconut source)


    def __fmap__(  #41 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> PropertyM[_coconut_typevar_B_0]:  #42 (line in Coconut source)
        return PropertyM(  #41 (line in Coconut source)
            lambda k: self.unPropertyM(_coconut_base_compose(func, (k, 0, False))))  #42 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], PropertyM[_coconut_typevar_B_1]]) -> PropertyM[_coconut_typevar_B_1]:  #45 (line in Coconut source)
        return PropertyM(lambda k: self.unPropertyM(lambda x: asPropertyM(func(x)).unPropertyM(k)))  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def __fail__(msg: str) -> PropertyM[T.Any]:  #49 (line in Coconut source)
        return _coconut_tail_call_of(stop)(counterexample(msg, False))  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def __lift__(m: T.Any) -> PropertyM[T.Any]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(run)(m)  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def __liftIO__(io: T.Any) -> PropertyM[T.Any]:  #55 (line in Coconut source)
        from prelude.base.classes import liftIO  #56 (line in Coconut source)
        return _coconut_tail_call_of(run)(liftIO(io))  #57 (line in Coconut source)


    def __repr__(self) -> str:  #59 (line in Coconut source)
        return "<PropertyM>"  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unPropertyM',))  #59 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def asPropertyM(m: PropertyM[_coconut_typevar_A_1]) -> PropertyM[_coconut_typevar_A_1]:  #62 (line in Coconut source)
    """
    asPropertyM :: PropertyM m a -> PropertyM m a
    -- resolves placeholders like pure(x) and lift(m) to PropertyM
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, PropertyM.__pure__(None))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asPropertyM)  #62 (line in Coconut source)


def run(m: T.Any) -> PropertyM[T.Any]:  #70 (line in Coconut source)
    """
    run :: Monad m => m a -> PropertyM m a
    -- runs an action of the monad being tested
    """  #74 (line in Coconut source)
    return PropertyM(  #75 (line in Coconut source)
        lambda k: Gen(  #76 (line in Coconut source)
            lambda n, r: (bind)(m, (lambda x: k(x).run(n, r)))))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #70 (line in Coconut source)


def stop(prop: T.Any) -> PropertyM[T.Any]:  #82 (line in Coconut source)
    """
    stop :: (Testable prop, Monad m) => prop -> PropertyM m a
    -- ends the test here, with prop
    """  #86 (line in Coconut source)
    return PropertyM(lambda _: Gen.__pure__(pure(property(prop))))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stop)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def assert_(ok: bool) -> PropertyM[Unit]:  #90 (line in Coconut source)
    """
    assert :: Monad m => Bool -> PropertyM m ()
    """  #93 (line in Coconut source)
    if ok:  #94 (line in Coconut source)
        return _coconut_tail_call_of(PropertyM.__pure__)(())  #94 (line in Coconut source)
    return _coconut_tail_call_of(stop)(False)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def assertWith(ok: bool, msg: str) -> PropertyM[Unit]:  #97 (line in Coconut source)
    """
    assertWith :: Monad m => Bool -> String -> PropertyM m ()
    -- shows msg if the test fails (here or later on)
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of((bind))(monitor(_coconut_partial(counterexample, (" Passed: " if ok else " Failed: ") + msg)),  #102 (line in Coconut source)
        (lambda _: assert_(ok)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertWith)  #97 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def pre(ok: bool) -> PropertyM[Unit]:  #107 (line in Coconut source)
    """
    pre :: Monad m => Bool -> PropertyM m ()
    -- discards the test case unless ok
    """  #111 (line in Coconut source)
    if ok:  #112 (line in Coconut source)
        return _coconut_tail_call_of(PropertyM.__pure__)(())  #112 (line in Coconut source)
    return _coconut_tail_call_of(stop)(Property(const(_outcome_rose(None))))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pre)  #107 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #115 (line in Coconut source)

def pick(gen: Gen[_coconut_typevar_A_2]) -> PropertyM[_coconut_typevar_A_2]:  #115 (line in Coconut source)
    """
    pick :: (Monad m, Show a) => Gen a -> PropertyM m a
    -- a random value (that's shown if the test fails, but not shrunk)
    """  #119 (line in Coconut source)
    return PropertyM(lambda k: Gen(lambda n, r: _picked(gen.run(n, r), k, n, r)))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pick)  #115 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _picked(x: T.Any, k: _coconut.typing.Callable[[T.Any], Gen[T.Any]], n: int, r: T.Any) -> T.Any:  #123 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda prop: forAll(Gen.__pure__(x), const(prop)), k(x).run(n, r))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_picked)  #123 (line in Coconut source)


def monitor(func: _coconut.typing.Callable[[Property], Property]) -> PropertyM[Unit]:  #127 (line in Coconut source)
    """
    monitor :: Monad m => (Property -> Property) -> PropertyM m ()
    -- applies func (e.g. label$("big"), or counterexample$(msg)) to the
    --  property being tested
    """  #132 (line in Coconut source)
    return PropertyM(lambda k: (fmap)(_coconut_partial(fmap, func), k(())))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monitor)  #127 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def wp(m: T.Any, k: _coconut.typing.Callable[[T.Any], PropertyM[T.Any]]) -> PropertyM[T.Any]:  #136 (line in Coconut source)
    """
    wp :: Monad m => m a -> (a -> PropertyM m b) -> PropertyM m b
    -- the weakest precondition for m to establish k
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(run(m).__bind__)(k)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wp)  #136 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def forAllM(gen: Gen[T.Any], k: _coconut.typing.Callable[[T.Any], PropertyM[T.Any]]) -> PropertyM[T.Any]:  #144 (line in Coconut source)
    """
    forAllM :: (Monad m, Show a) => Gen a -> (a -> PropertyM m b) -> PropertyM m b
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(pick(gen).__bind__)(k)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllM)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def assertException(pred: _coconut.typing.Callable[[Exception], bool], thunk: _coconut.typing.Callable[[], T.Any]) -> PropertyM[Unit]:  #151 (line in Coconut source)
    """
    assertException :: Exception exception => (exception -> Bool) -> a -> PropertyM IO ()
    -- thunk() must raise an exception that satisfies pred
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(assertExceptionIO)(pred, IO(thunk))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertException)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _raises(pred: _coconut.typing.Callable[[Exception], bool], action: IO[T.Any]) -> bool:  #159 (line in Coconut source)
    try:  #160 (line in Coconut source)
        unIO(action)  #161 (line in Coconut source)
    except Exception as exc:  #162 (line in Coconut source)
        return _coconut_tail_call_of(pred)(exc)  #163 (line in Coconut source)
    return False  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raises)  #159 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def assertExceptionIO(pred: _coconut.typing.Callable[[Exception], bool], action: IO[T.Any]) -> PropertyM[Unit]:  #167 (line in Coconut source)
    """
    assertExceptionIO :: Exception exception => (exception -> Bool) -> IO a -> PropertyM IO ()
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(run(IO(lambda: _raises(pred, action))).__bind__)(  #171 (line in Coconut source)
        lambda ok: assertWith(ok, "expected an exception"))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertExceptionIO)  #167 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def monadic(runner: _coconut.typing.Callable[[T.Any], T.Any], m: PropertyM[T.Any]) -> Property:  #176 (line in Coconut source)
    """
    monadic :: (Testable a, Monad m) => (m Property -> Property) -> PropertyM m a -> Property
    -- runner runs an action of the monad, giving the property in it, e.g.
    --  s => evalState(s, 0)
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(Property)(  #182 (line in Coconut source)
        lambda n, r: property(runner(asPropertyM(m).unPropertyM(_finish).run(n, r))).rose(  #183 (line in Coconut source)
            n, r))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadic)  #176 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _finish(result: T.Any) -> Gen[T.Any]:  #189 (line in Coconut source)
    return _coconut_tail_call_of(Gen.__pure__)(  #189 (line in Coconut source)
        pure(property(True if result == () else result)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def monadicIO(m: PropertyM[T.Any]) -> Property:  #194 (line in Coconut source)
    """
    monadicIO :: Testable a => PropertyM IO a -> Property
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(monadic)(lambda io: ioProperty((asTypeOf)(io, IO(lambda: None))), m)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadicIO)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def monadicST(m: PropertyM[T.Any]) -> Property:  #201 (line in Coconut source)
    """
    monadicST :: Testable a => (forall s. PropertyM (ST s) a) -> Property
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(monadic)(lambda st: runST((asTypeOf)(st, IO(lambda: None))), m)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadicST)  #201 (line in Coconut source)


__all__ = [  #208 (line in Coconut source)
    "PropertyM",  #209 (line in Coconut source)
    "asPropertyM",  #210 (line in Coconut source)
    "run",  #211 (line in Coconut source)
    "stop",  #212 (line in Coconut source)
    "assert_",  #213 (line in Coconut source)
    "assertWith",  #214 (line in Coconut source)
    "pre",  #215 (line in Coconut source)
    "pick",  #216 (line in Coconut source)
    "monitor",  #217 (line in Coconut source)
    "wp",  #218 (line in Coconut source)
    "forAllM",  #219 (line in Coconut source)
    "assertException",  #220 (line in Coconut source)
    "assertExceptionIO",  #221 (line in Coconut source)
    "monadic",  #222 (line in Coconut source)
    "monadicIO",  #223 (line in Coconut source)
    "monadicST"]  #224 (line in Coconut source)

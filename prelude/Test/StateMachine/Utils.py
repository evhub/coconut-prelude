#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9572f7c2

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/StateMachine/Utils.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.StateMachine.Utils: properties, generators, and shrinking.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Test.QuickCheck import collect  #9 (line in Coconut source)
from prelude.Test.QuickCheck import conjoin  #9 (line in Coconut source)
from prelude.Test.QuickCheck import disjoin  #9 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #9 (line in Coconut source)
from prelude.Test.QuickCheck import Property  #9 (line in Coconut source)
from prelude.Test.QuickCheck import property  #9 (line in Coconut source)
from prelude.Test.QuickCheck import shrinkList  #9 (line in Coconut source)
from prelude.Test.QuickCheck import whenFail  #9 (line in Coconut source)
from prelude.Test.QuickCheck.Monadic import monitor  #12 (line in Coconut source)
from prelude.Test.QuickCheck.Monadic import PropertyM  #12 (line in Coconut source)


@_coconut_tco  #15 (line in Coconut source)
def liftProperty(prop: T.Any) -> PropertyM[Unit]:  #15 (line in Coconut source)
    """
    liftProperty :: Monad m => Property -> PropertyM m ()
    -- another property that has to hold
    """  #19 (line in Coconut source)
    return _coconut_tail_call_of(monitor)(lambda rest: conjoin([prop, rest]))  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftProperty)  #15 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def whenFailM(action: IO[T.Any], prop: T.Any) -> PropertyM[Unit]:  #23 (line in Coconut source)
    """
    whenFailM :: Monad m => IO () -> Property -> PropertyM m ()
    """  #26 (line in Coconut source)
    return _coconut_tail_call_of(liftProperty)(whenFail(action, prop))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenFailM)  #23 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)

@_coconut_tco  #33 (line in Coconut source)
def anyP(p: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> Property:  #30 (line in Coconut source)
    """
    anyP :: (a -> Property) -> [a] -> Property
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(disjoin)([p(x) for x in xs] or [False,])  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyP)  #30 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def suchThatEither(gen: Gen[_coconut_typevar_A_1], p: _coconut.typing.Callable[[_coconut_typevar_A_1], bool]) -> Gen[Either[T.List[_coconut_typevar_A_1], _coconut_typevar_A_1]]:  #37 (line in Coconut source)
    """
    suchThatEither :: Gen a -> (a -> Bool) -> Gen (Either [a] a)
    -- a value that passes a test, or if there's none in many tries, those that didn't
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda size, rng: _tried(gen, p, rng, 0, max(size, 100), []))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatEither)  #37 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _tried(  #45 (line in Coconut source)
    gen: T.Any,  #46 (line in Coconut source)
    p: T.Any,  #47 (line in Coconut source)
    rng: T.Any,  #48 (line in Coconut source)
    k: int,  #49 (line in Coconut source)
    n: int,  #50 (line in Coconut source)
    failed: T.List[T.Any]  #51 (line in Coconut source)
    ) -> T.Any:  #52 (line in Coconut source)
    while True:  #45 (line in Coconut source)
        _coconut_where_x_0 = gen.run(2 * k + n, rng) if n else None  #56 (line in Coconut source)


        if n == 0:  #53 (line in Coconut source)
            return _coconut_tail_call_of(Left)(failed)  #53 (line in Coconut source)
        if p(_coconut_where_x_0):  #53 (line in Coconut source)
            return _coconut_tail_call_of(Right)(_coconut_where_x_0)  #53 (line in Coconut source)
        try:  #53 (line in Coconut source)
            _coconut_tre_check_0 = _tried is _coconut_recursive_func_0  #53 (line in Coconut source)
        except _coconut.NameError:  #53 (line in Coconut source)
            _coconut_tre_check_0 = False  #53 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #53 (line in Coconut source)
            (gen, p, rng, k, n, failed,) = (  #53 (line in Coconut source)
                gen, p, rng, k + 1, n - 1, failed + [_coconut_where_x_0,],)  #54 (line in Coconut source)
            continue  #53 (line in Coconut source)
        else:  #53 (line in Coconut source)
            return _coconut_tail_call_of(_tried)(  #53 (line in Coconut source)
                gen, p, rng, k + 1, n - 1, failed + [_coconut_where_x_0,])  #54 (line in Coconut source)
        return None  #45 (line in Coconut source)

_coconut_recursive_func_0 = _tried  #45 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tried)  #45 (line in Coconut source)


def collects(xs: _coconut.typing.Iterable[T.Any], prop: T.Any) -> Property:  #59 (line in Coconut source)
    """
    collects :: Show a => [a] -> Property -> Property
    """  #62 (line in Coconut source)
    return reduce(lambda so_far, x: collect(x, so_far), xs, property(prop))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collects)  #59 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #66 (line in Coconut source)

def pickOneReturnRest(xs: T.List[_coconut_typevar_A_2]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_2, T.List[_coconut_typevar_A_2]])]:  #66 (line in Coconut source)
    """
    pickOneReturnRest :: [a] -> [(a, [a])]
    """  #69 (line in Coconut source)
    return [(x, xs[:i] + xs[i + 1:]) for i, x in enumerate(xs)]  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pickOneReturnRest)  #66 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #73 (line in Coconut source)

def pickOneReturnRestL(xss: T.List[T.List[_coconut_typevar_A_3]]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_3, T.List[T.List[_coconut_typevar_A_3]]])]:  #73 (line in Coconut source)
    """
    pickOneReturnRestL :: [[a]] -> [(a, [[a]])]
    """  #76 (line in Coconut source)
    return [  #77 (line in Coconut source)
        (x, xss[:i] + [rest,] + xss[i + 1:])  #78 (line in Coconut source)
        for i, xs in enumerate(xss)  #79 (line in Coconut source)
        for x, rest in pickOneReturnRest(xs)]  #80 (line in Coconut source)


# Shrinking things that go on from each other:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pickOneReturnRestL)  #73 (line in Coconut source)


class _coconut_union_ShouldShrink(_coconut.union_base):  #87 (line in Coconut source)
    """
    data ShouldShrink = MustShrink | DontShrink
    """  #90 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    if TYPE_CHECKING:  #87 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MustShrink], _coconut.typing.Type[DontShrink]], ...]]'  #87 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ShouldShrink]]'  #87 (line in Coconut source)
    else:  #87 (line in Coconut source)
        _coconut_union_variants = ('MustShrink', 'DontShrink')  #87 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ShouldShrink = _coconut.class_named(_coconut_py_str('ShouldShrink'))(_coconut_union_ShouldShrink)  #87 (line in Coconut source)
class MustShrink(_coconut_union_ShouldShrink, _coconut.collections.namedtuple("MustShrink", ()), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ()  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

class DontShrink(_coconut_union_ShouldShrink, _coconut.collections.namedtuple("DontShrink", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)



if TYPE_CHECKING:  #87 (line in Coconut source)
    ShouldShrink: _coconut.typing.TypeAlias = MustShrink | DontShrink  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    _coconut_union_ShouldShrink.__union_variants__ = (MustShrink, DontShrink)  #87 (line in Coconut source)
    _coconut_union_ShouldShrink.__union__ = _coconut_union_ShouldShrink  #87 (line in Coconut source)
    ShouldShrink = _coconut_union_ShouldShrink  #87 (line in Coconut source)

_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #95 (line in Coconut source)
if TYPE_CHECKING:  #95 (line in Coconut source)
    _Step = _coconut.TypeAliasType("_Step", '_coconut.typing.Callable[[ShouldShrink, _coconut_typevar_S_0, _coconut_typevar_A_4], _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_A_4])]]', type_params=(_coconut_typevar_S_0, _coconut_typevar_A_4,))  # type: _coconut.typing.TypeAlias  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    _Step = _coconut_type_alias('_Step', '_coconut.typing.Callable[[ShouldShrink, _coconut_typevar_S_0, _coconut_typevar_A_4], _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_A_4])]]', _coconut.globals(), None, None, (_coconut_typevar_S_0, _coconut_typevar_A_4,))  #95 (line in Coconut source)



if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def inSequence(step: _Step[T.Any, T.Any], how: ShouldShrink, state: T.Any, xs: T.List[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #98 (line in Coconut source)
        """
    (ShouldShrink -> s -> a -> [(s, a)]) -> ShouldShrink -> s -> [a] -> [(s, [a])]
    -- a list whose elements each go on from a state that those before leave. Its first argument
    -- gives what an element can become: with DontShrink, only itself if it's still possible, and
    -- otherwise each way to shrink it. With MustShrink, exactly one of them is shrunk
    """  #98 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #98 (line in Coconut source)
            if _coconut.isinstance(how, DontShrink) or _coconut.isinstance(how, MustShrink):  #98 (line in Coconut source)
                pass  #98 (line in Coconut source)
            else:  #98 (line in Coconut source)
                _coconut.match_must_be_total(how)  #98 (line in Coconut source)
        if _coconut.isinstance(how, DontShrink):  #111 (line in Coconut source)
            return _kept(step, state, xs, [])  #111 (line in Coconut source)
        if _coconut.isinstance(how, MustShrink):  #113 (line in Coconut source)
            return (found  #113 (line in Coconut source)
                for before, done, x, rest in unfold(_coconut_partial(_going_on, step), (state, [], xs))  #114 (line in Coconut source)
                for after, smaller in step(MustShrink(), before, x)  #115 (line in Coconut source)
                for found in _kept(step, after, rest, done + [smaller,]))  #116 (line in Coconut source)


        raise _coconut.NotImplementedError  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('2 step, how, state, xs', {"step": '_Step[T.Any, T.Any]', "how": 'ShouldShrink', "state": 'T.Any', "xs": 'T.List[T.Any]', "return": '_coconut.typing.Iterable[T.Any]'})  #98 (line in Coconut source)
    def inSequence(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """
    (ShouldShrink -> s -> a -> [(s, a)]) -> ShouldShrink -> s -> [a] -> [(s, [a])]
    -- a list whose elements each go on from a state that those before leave. Its first argument
    -- gives what an element can become: with DontShrink, only itself if it's still possible, and
    -- otherwise each way to shrink it. With MustShrink, exactly one of them is shrunk
    """  #98 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #98 (line in Coconut source)
        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("step" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("xs" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #111 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #111 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("xs")  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, DontShrink):  #111 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is DontShrink and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, DontShrink, 'DontShrink', 0)  #111 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_1  #111 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_2  #111 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                step = _coconut_match_set_name_step  #111 (line in Coconut source)
                state = _coconut_match_set_name_state  #111 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #111 (line in Coconut source)

                return _coconut_tail_call_of(_kept)(step, state, xs, [])  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("step" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("xs" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #112 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #112 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("xs")  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MustShrink):  #112 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is MustShrink and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, MustShrink, 'MustShrink', 0)  #112 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_5  #112 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_6  #112 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                step = _coconut_match_set_name_step  #112 (line in Coconut source)
                state = _coconut_match_set_name_state  #112 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #112 (line in Coconut source)

                return (found  #113 (line in Coconut source)
                    for before, done, x, rest in unfold(_coconut_partial(_going_on, step), (state, [], xs))  #114 (line in Coconut source)
                    for after, smaller in step(MustShrink(), before, x)  #115 (line in Coconut source)
                    for found in _kept(step, after, rest, done + [smaller,]))  #116 (line in Coconut source)



        if _coconut_match_check_0 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def inSequence', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




if TYPE_CHECKING:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def _kept(step: _Step[T.Any, T.Any], state: T.Any, xs: T.List[T.Any], done: T.List[T.Any]) -> T.List[T.Any]:  #120 (line in Coconut source)
        """The rest of a list, as it is, if it's possible."""  #120 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #128 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) == 0:  #128 (line in Coconut source)
            return [(state, done),]  #128 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #129 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) >= 1:  #129 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            rest = _coconut.list(xs)[1:]  #129 (line in Coconut source)
            found = list(step(DontShrink(), state, x))  #130 (line in Coconut source)
            return _kept(step, found[0][0], rest, done + [found[0][1],]) if found else []  #131 (line in Coconut source)


        raise _coconut.NotImplementedError  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('3 step, state, xs, done', {"step": '_Step[T.Any, T.Any]', "state": 'T.Any', "xs": 'T.List[T.Any]', "done": 'T.List[T.Any]', "return": 'T.List[T.Any]'})  #120 (line in Coconut source)
    def _kept(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """The rest of a list, as it is, if it's possible."""  #120 (line in Coconut source)
        while True:  #120 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #120 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #120 (line in Coconut source)
            if not _coconut_match_check_1:  #128 (line in Coconut source)
                if not TYPE_CHECKING:  #128 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[2]) if (_coconut.isinstance(_coconut_match_args[2], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[2], _coconut.list) or _coconut.isinstance(_coconut_match_args[2], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[2], "ndim", 1) != 0)) else -1) if 3 <= _coconut_match_args_len <= 4 else -1  #128 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #128 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_args[1]  #128 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[2]  #128 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #128 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #128 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_9  #128 (line in Coconut source)
                            if not _coconut_match_kwargs:  #128 (line in Coconut source)
                                _coconut_match_check_1 = True  #128 (line in Coconut source)
                    if _coconut_match_check_1:  #128 (line in Coconut source)
                        state = _coconut_match_set_name_state  #128 (line in Coconut source)
                        done = _coconut_match_set_name_done  #128 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #128 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, state, [], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)

                        return [(state, done),]  #128 (line in Coconut source)

            if not _coconut_match_check_1:  #129 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #129 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("step" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                        _coconut_match_set_name_step = _coconut_match_args[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_args[1]  #129 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[2]  #129 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #129 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) >= 1):  #129 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[0]  #129 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_11  #129 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.list(_coconut_match_temp_10)[1:]  #129 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_12  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_1 = True  #129 (line in Coconut source)
                    if _coconut_match_check_1:  #129 (line in Coconut source)
                        step = _coconut_match_set_name_step  #129 (line in Coconut source)
                        state = _coconut_match_set_name_state  #129 (line in Coconut source)
                        x = _coconut_match_set_name_x  #129 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #129 (line in Coconut source)
                        done = _coconut_match_set_name_done  #129 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #129 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(step, state, [x] + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                        found = list(step(DontShrink(), state, x))  #130 (line in Coconut source)
                        if found:  #131 (line in Coconut source)
                            try:  #131 (line in Coconut source)
                                _coconut_tre_check_0 = _kept is _coconut_recursive_func_1  #131 (line in Coconut source)
                            except _coconut.NameError:  #131 (line in Coconut source)
                                _coconut_tre_check_0 = False  #131 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #131 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (step, found[0][0], rest, done + [found[0][1],],), {}  #131 (line in Coconut source)
                                continue  #131 (line in Coconut source)
                            else:  #131 (line in Coconut source)
                                return _coconut_tail_call_of(_kept)(step, found[0][0], rest, done + [found[0][1],])  #131 (line in Coconut source)
                        return []  #131 (line in Coconut source)



            if _coconut_match_check_1 is False:  #120 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _kept', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)
            return None  #120 (line in Coconut source)

    _coconut_recursive_func_1 = _kept  #120 (line in Coconut source)



if TYPE_CHECKING:  #134 (line in Coconut source)
    def _going_on(step: _Step[T.Any, T.Any], so_far: T.Any) -> T.Any:  #134 (line in Coconut source)
        """An element, the state before it, and what's on both sides of it; and those of the next."""  #134 (line in Coconut source)

        if so_far is None:  #137 (line in Coconut source)
            return None  #137 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((so_far,)))  #138 (line in Coconut source)
        if _coconut.isinstance(so_far, _coconut.abc.Sequence) and not _coconut.isinstance(so_far, (_coconut.str, _coconut.bytes)) and _coconut.len(so_far) == 3 and _coconut.bool():  #138 (line in Coconut source)
            _coconut_case_item_0 = so_far[2]  # pyright: ignore[reportGeneralTypeIssues]  #138 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #138 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #138 (line in Coconut source)
            return None  #138 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((so_far,)))  #139 (line in Coconut source)
        if _coconut.isinstance(so_far, _coconut.abc.Sequence) and not _coconut.isinstance(so_far, (_coconut.str, _coconut.bytes)) and _coconut.len(so_far) == 3 and _coconut.bool():  #139 (line in Coconut source)
            _coconut_case_item_1 = so_far[2]  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #139 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #139 (line in Coconut source)
            state = so_far[0]  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
            done = so_far[1]  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
            x = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_1)[1:]  #139 (line in Coconut source)
            found = list(step(DontShrink(), state, x))  #140 (line in Coconut source)
            return (  #141 (line in Coconut source)
                (state, done, x, rest),  #142 (line in Coconut source)
                (found[0][0], done + [found[0][1],], rest) if found else None)  #143 (line in Coconut source)


        raise _coconut.NotImplementedError  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_match_params('2 step, so_far', {"step": '_Step[T.Any, T.Any]', "so_far": 'T.Any', "return": 'T.Any'})  #134 (line in Coconut source)
    def _going_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """An element, the state before it, and what's on both sides of it; and those of the next."""  #134 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        if not _coconut_match_check_2:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2:  #137 (line in Coconut source)
                if _coconut_match_args[1] is None:  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_2 = True  #137 (line in Coconut source)
            if _coconut_match_check_2:  #137 (line in Coconut source)

                return None  #137 (line in Coconut source)

        if not _coconut_match_check_2:  #138 (line in Coconut source)
            if not TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #138 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #138 (line in Coconut source)
                if _coconut_match_args_len == 2:  #138 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #138 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 3):  #138 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[2]  #138 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 0):  #138 (line in Coconut source)
                            if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                _coconut_match_check_2 = True  #138 (line in Coconut source)
                if _coconut_match_check_2:  #138 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #138 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (_, _, []))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #138 (line in Coconut source)

                    return None  #138 (line in Coconut source)

        if not _coconut_match_check_2:  #139 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #139 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("step" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                    _coconut_match_set_name_step = _coconut_match_args[0]  #139 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #139 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 3):  #139 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_temp_15[0]  #139 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_15[1]  #139 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[2]  #139 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) >= 1):  #139 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #139 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut.list(_coconut_match_temp_16)[1:]  #139 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_17  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_2 = True  #139 (line in Coconut source)
                if _coconut_match_check_2:  #139 (line in Coconut source)
                    step = _coconut_match_set_name_step  #139 (line in Coconut source)
                    state = _coconut_match_set_name_state  #139 (line in Coconut source)
                    done = _coconut_match_set_name_done  #139 (line in Coconut source)
                    x = _coconut_match_set_name_x  #139 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #139 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #139 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(step, (state, done, [x] + rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #139 (line in Coconut source)

                    found = list(step(DontShrink(), state, x))  #140 (line in Coconut source)
                    return ((state, done, x, rest),  #142 (line in Coconut source)
                        (found[0][0], done + [found[0][1],], rest) if found else None)  #143 (line in Coconut source)



        if _coconut_match_check_2 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _going_on', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #147 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def withoutSome(xs: T.List[_coconut_typevar_A_5]) -> _coconut.typing.Iterable[T.List[_coconut_typevar_A_5]]:  #147 (line in Coconut source)
    """The list without some of its elements, from the fewest that are left."""  #148 (line in Coconut source)
    return _coconut_tail_call_of(shrinkList)(const(()), xs)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutSome)  #147 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "liftProperty",  #153 (line in Coconut source)
    "whenFailM",  #154 (line in Coconut source)
    "anyP",  #155 (line in Coconut source)
    "suchThatEither",  #156 (line in Coconut source)
    "collects",  #157 (line in Coconut source)
    "pickOneReturnRest",  #158 (line in Coconut source)
    "pickOneReturnRestL",  #159 (line in Coconut source)
    "ShouldShrink",  #160 (line in Coconut source)
    "MustShrink",  #161 (line in Coconut source)
    "DontShrink",  #162 (line in Coconut source)
    "inSequence",  #163 (line in Coconut source)
    "withoutSome"]  #164 (line in Coconut source)

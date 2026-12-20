#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc90408d0

# Compiled with Coconut version 3.3.1-post_dev14
# This file was compiled from ../../prelude-source/Test/QuickCheck.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.QuickCheck: property-based testing (the QuickCheck package).

A property is a bool, a function whose parameters are annotated with the
types to generate (checked for random arguments of those types), or a
Property built with forAll, (==>), label, counterexample, and so on.
quickCheck runs it on random inputs and, when it fails, shrinks the
counterexample to a minimal one:

    def prop_reverse(xs: list[int]) -> bool =
        xs[::-1][::-1] == xs

    unIO(quickCheck(prop_reverse))  # +++ OK, passed 100 tests.

Generators are values of the Gen monad (choose, elements, oneof,
frequency, listOf, sized, ...), and arbitrary(type) gives a type's
generator. A class can define its own with a classmethod
__arbitrary__(cls, *type_args) -> Gen (and a method
__shrink__(self, *type_args) -> iterable); data types without one are
generated field by field from their annotations.

Since custom operators bind more tightly than comparisons, write
(x > 0) ==> (x == 1) with parentheses.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev14', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #26 (line in Coconut source)
import random as _random  #27 (line in Coconut source)
import string as _string  #28 (line in Coconut source)
import builtins as _builtins  #29 (line in Coconut source)
import collections.abc as _abc  #30 (line in Coconut source)

from prelude.util import type_parts  #32 (line in Coconut source)
from prelude.base.classes import asTypeOf  #33 (line in Coconut source)
from prelude.base.classes import fmap  #33 (line in Coconut source)
from prelude.base.types import Maybe  #34 (line in Coconut source)
from prelude.base.types import Just  #34 (line in Coconut source)
from prelude.base.types import nothing  #34 (line in Coconut source)
from prelude.base.types import Either  #34 (line in Coconut source)
from prelude.base.types import Left  #34 (line in Coconut source)
from prelude.base.types import Right  #34 (line in Coconut source)
from prelude.base.show import show  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)


# Generators:


class Gen(_coconut.typing.NamedTuple("Gen", [("run", '_coconut.typing.Callable[[int, _random.Random], T.Any]')])):  #42 (line in Coconut source)
    """
    newtype Gen a = MkGen {unGen :: QCGen -> Int -> a}
    -- Gen(run) generates a value with run(size, rng); Gen is a Monad
    """  #46 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('run',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __pure__(x: T.Any) -> Gen:  #48 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(const(x))  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> Gen:  #50 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(lambda n, r: func(self.run(n, r)))  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __bind__(self, func: T.Any) -> Gen:  #53 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(lambda n, r: asGen(func(self.run(n, r))).run(n, r))  #54 (line in Coconut source)


    def __repr__(self) -> str:  #56 (line in Coconut source)
        return "<Gen>"  #56 (line in Coconut source)



@_coconut_tco  #59 (line in Coconut source)
def asGen(g: T.Any) -> Gen:  #59 (line in Coconut source)
    """
    asGen :: Gen a -> Gen a
    -- resolves placeholders like pure(x) to Gen
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(g, Gen.__pure__(None))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asGen)  #59 (line in Coconut source)


def choose(bounds: (_coconut.typing.Tuple[T.Any, T.Any])) -> Gen:  #67 (line in Coconut source)
    """
    choose :: Random a => (a, a) -> Gen a
    -- a uniformly random value in the inclusive range (ints or floats)
    """  #71 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = bounds  #73 (line in Coconut source)


    return Gen(lambda _, r: r.randint(_coconut_where_lo_0, _coconut_where_hi_0) if (isinstance)(_coconut_where_lo_0, int) and (isinstance)(_coconut_where_hi_0, int) else r.uniform(_coconut_where_lo_0, _coconut_where_hi_0))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def elements(xs: _coconut.typing.Sequence[T.Any]) -> Gen:  #76 (line in Coconut source)
    """
    elements :: [a] -> Gen a
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda _, r: r.choice(xs))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def oneof(gens: _coconut.typing.Sequence[Gen]) -> Gen:  #83 (line in Coconut source)
    """
    oneof :: [Gen a] -> Gen a
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: asGen(r.choice(gens)).run(n, r))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneof)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def frequency(weighted: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, Gen])]) -> Gen:  #90 (line in Coconut source)
    """
    frequency :: [(Int, Gen a)] -> Gen a
    -- picks a generator with probability proportional to its weight
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: asGen(r.choices([g for _, g in weighted], weights=[w for w, _ in weighted])[0]).run(n, r))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frequency)  #90 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def sized(func: _coconut.typing.Callable[[int], Gen]) -> Gen:  #98 (line in Coconut source)
    """
    sized :: (Int -> Gen a) -> Gen a
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: asGen(func(n)).run(n, r))  #102 (line in Coconut source)


#: getSize :: Gen Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #98 (line in Coconut source)


getSize: Gen = Gen(lambda n, _: n)  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def resize(n: int, g: Gen) -> Gen:  #109 (line in Coconut source)
    """
    resize :: Int -> Gen a -> Gen a
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda _, r: g.run(n, r))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resize)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def scale(func: _coconut.typing.Callable[[int], int], g: Gen) -> Gen:  #116 (line in Coconut source)
    """
    scale :: (Int -> Int) -> Gen a -> Gen a
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: g.run(func(n), r))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scale)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def vectorOf(k: int, g: Gen) -> Gen:  #123 (line in Coconut source)
    """
    vectorOf :: Int -> Gen a -> Gen [a]
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: [g.run(n, r) for _ in range(k)])  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorOf)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def listOf(g: Gen) -> Gen:  #130 (line in Coconut source)
    """
    listOf :: Gen a -> Gen [a]
    -- a list of length 0 to the size
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: vectorOf(r.randint(0, n), g).run(n, r))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf)  #130 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def listOf1(g: Gen) -> Gen:  #138 (line in Coconut source)
    """
    listOf1 :: Gen a -> Gen [a]
    -- a non-empty list
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: vectorOf(r.randint(1, max(1, n)), g).run(n, r))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listOf1)  #138 (line in Coconut source)


def _such_that(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool], n: int, r: _random.Random) -> T.Any:  #146 (line in Coconut source)
    return ((next)((filter)(pred, (fmap)(lambda k: g.run(k, r), iterate(lambda k: k + 1, n)))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_such_that)  #146 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def suchThat(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool]) -> Gen:  #155 (line in Coconut source)
    """
    suchThat :: Gen a -> (a -> Bool) -> Gen a
    -- retries (with growing sizes) until pred holds
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(_coconut_partial(_such_that, g, pred))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThat)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def suchThatMaybe(g: Gen, pred: _coconut.typing.Callable[[T.Any], bool]) -> Gen:  #163 (line in Coconut source)
    """
    suchThatMaybe :: Gen a -> (a -> Bool) -> Gen (Maybe a)
    -- like suchThat, but gives up (with Nothing) after a few tries
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: ((_coconut_complex_partial(next, {1: nothing}, 2, ()))((fmap)(Just, (filter)(pred, (fmap)(lambda k: g.run(k, r), range(n, 2 * n + 20)))))))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suchThatMaybe)  #163 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def sublistOf(xs: _coconut.typing.Sequence[T.Any]) -> Gen:  #177 (line in Coconut source)
    """
    sublistOf :: [a] -> Gen [a]
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda _, r: [x for x in xs if r.random() < 0.5])  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sublistOf)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def shuffle(xs: _coconut.typing.Sequence[T.Any]) -> Gen:  #184 (line in Coconut source)
    """
    shuffle :: [a] -> Gen [a]
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda _, r: r.sample(list(xs), len(xs)))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def generate(g: Gen) -> IO:  #191 (line in Coconut source)
    """
    generate :: Gen a -> IO a
    -- one value, at size 30
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: g.run(30, _random.Random()))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #191 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def sample_(g: Gen) -> IO:  #199 (line in Coconut source)
    """
    sample' :: Gen a -> IO [a]
    -- eleven values, at sizes 0, 2, ..., 20
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _sample(g, _random.Random()))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample_)  #199 (line in Coconut source)


def _sample(g: Gen, r: _random.Random) -> T.List[T.Any]:  #207 (line in Coconut source)
    return [g.run(n, r) for n in range(0, 21, 2)]  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample)  #207 (line in Coconut source)


def sample(g: Gen) -> IO:  #211 (line in Coconut source)
    """
    sample :: Show a => Gen a -> IO ()
    -- prints eleven values, at sizes 0, 2, ..., 20
    """  #215 (line in Coconut source)
    return (fmap)(lambda xs: ident((), side_effect=lambda _: [_builtins.print(show(x)) for x in xs]), sample_(g))  #216 (line in Coconut source)


# Arbitrary and shrinking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sample)  #211 (line in Coconut source)


_chars = _string.ascii_letters + _string.digits + _string.punctuation + " \n"  #222 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _arbitrary_char(n: int, r: _random.Random) -> str:  #225 (line in Coconut source)
    if r.random() < 0.9:  #226 (line in Coconut source)
        return _coconut_tail_call_of(r.choice)(_chars)  #226 (line in Coconut source)
    return chr(r.randint(0x80, 0xD7FF))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_char)  #225 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _type_hints(cls: T.Any) -> T.Dict[str, T.Any]:  #229 (line in Coconut source)
    if hasattr(cls, "__annotations__"):  #230 (line in Coconut source)
        return _coconut_tail_call_of(T.get_type_hints)(cls)  #230 (line in Coconut source)
    return {}  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_hints)  #229 (line in Coconut source)


def _data_fields(cls: T.Any) -> T.List[T.Any]:  #233 (line in Coconut source)
    _coconut_where_hints_0 = _type_hints(cls)  #235 (line in Coconut source)


    return [_coconut_where_hints_0.get(name, T.Any) for name in cls._fields]  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_fields)  #233 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _arbitrary_data(cls: T.Any) -> Gen:  #238 (line in Coconut source)
    return _coconut_tail_call_of(Gen)(lambda n, r: cls(*(arbitrary(tp).run(n, r) for tp in _data_fields(cls))))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_data)  #238 (line in Coconut source)


def arbitrary(tp: T.Any=int) -> Gen:  #242 (line in Coconut source)
    """
    arbitrary :: Arbitrary a => Gen a
    -- the generator for a type: int, float, bool, str, list[a], tuple[a, b],
    --  tuple[a, ...], dict[k, v], frozenset[a], Maybe[a], Either[a, b],
    --  Optional/Union types, None, any class with __arbitrary__, or a data
    --  type with annotated fields (T.Any generates ints)
    """  #249 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #251 (line in Coconut source)


    return _arbitrary_as(_coconut_where_origin_0, _coconut_where_args_0, tp)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arbitrary)  #242 (line in Coconut source)


if TYPE_CHECKING:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    def _arbitrary_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Gen:  #254 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #254 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #254 (line in Coconut source)
else:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    @_coconut_mark_as_match  #255 (line in Coconut source)
    def _arbitrary_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)
        """arbitrary, given tp's origin and args."""  #254 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #254 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #254 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #254 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #254 (line in Coconut source)
        if TYPE_CHECKING:  #254 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #254 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #254 (line in Coconut source)
        if not _coconut_match_check_0:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #257 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #257 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                origin = _coconut_sentinel  #257 (line in Coconut source)
                args = _coconut_sentinel  #257 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #257 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #257 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #257 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_0  #257 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_1  #257 (line in Coconut source)
                if not _coconut_match_kwargs:  #257 (line in Coconut source)
                    _coconut_match_check_0 = True  #257 (line in Coconut source)
            if _coconut_match_check_0:  #257 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #257 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #257 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #257 (line in Coconut source)
                    args = _coconut_match_set_name_args  #257 (line in Coconut source)
            if _coconut_match_check_0 and not ((hasattr)(origin, "__arbitrary__")):  #257 (line in Coconut source)
                _coconut_match_check_0 = False  #257 (line in Coconut source)

            if _coconut_match_check_0:  #257 (line in Coconut source)

                    if TYPE_CHECKING:  #257 (line in Coconut source)
                        assert (hasattr)(origin, "__arbitrary__")  #257 (line in Coconut source)
                    return _coconut_tail_call_of(origin.__arbitrary__)(*args)  #257 (line in Coconut source)

        if not _coconut_match_check_0:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #258 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #258 (line in Coconut source)
                origin = _coconut_sentinel  #258 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #258 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #258 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_2  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_0 = True  #258 (line in Coconut source)
            if _coconut_match_check_0:  #258 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #258 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #258 (line in Coconut source)
            if _coconut_match_check_0 and not (origin is T.Any or origin is int):  #258 (line in Coconut source)
                _coconut_match_check_0 = False  #258 (line in Coconut source)

            if _coconut_match_check_0:  #258 (line in Coconut source)

                    if TYPE_CHECKING:  #258 (line in Coconut source)
                        assert origin is T.Any or origin is int  #258 (line in Coconut source)
                    return _coconut_tail_call_of(Gen)(lambda n, r: r.randint(-n, n))  #258 (line in Coconut source)

        if not _coconut_match_check_0:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #259 (line in Coconut source)
            if _coconut_match_args_len == 3:  #259 (line in Coconut source)
                if _coconut_match_args[0] == float:  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                        _coconut_match_check_0 = True  #259 (line in Coconut source)

            if _coconut_match_check_0:  #259 (line in Coconut source)

                    return _coconut_tail_call_of(Gen)(lambda n, r: r.uniform(-n, n) if r.random() < 0.8 else float(r.randint(-n, n)))  #259 (line in Coconut source)

        if not _coconut_match_check_0:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #260 (line in Coconut source)
            if _coconut_match_args_len == 3:  #260 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #260 (line in Coconut source)
                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                        _coconut_match_check_0 = True  #260 (line in Coconut source)

            if _coconut_match_check_0:  #260 (line in Coconut source)

                    return _coconut_tail_call_of(Gen)(lambda _, r: r.random() < 0.5)  #260 (line in Coconut source)

        if not _coconut_match_check_0:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
            if _coconut_match_args_len == 3:  #261 (line in Coconut source)
                if _coconut_match_args[0] == str:  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_0 = True  #261 (line in Coconut source)

            if _coconut_match_check_0:  #261 (line in Coconut source)

                    return _coconut_tail_call_of(Gen)(lambda n, r: "".join((_arbitrary_char(n, r) for _ in range(r.randint(0, n)))))  #261 (line in Coconut source)

        if not _coconut_match_check_0:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #262 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #262 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #262 (line in Coconut source)
                origin = _coconut_sentinel  #262 (line in Coconut source)
                tp = _coconut_sentinel  #262 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #262 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #262 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_3  #262 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                    _coconut_match_check_0 = True  #262 (line in Coconut source)
            if _coconut_match_check_0:  #262 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #262 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #262 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #262 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #262 (line in Coconut source)
            if _coconut_match_check_0 and not (origin is type(None) or tp is None):  #262 (line in Coconut source)
                _coconut_match_check_0 = False  #262 (line in Coconut source)

            if _coconut_match_check_0:  #262 (line in Coconut source)

                    if TYPE_CHECKING:  #262 (line in Coconut source)
                        assert origin is type(None) or tp is None  #262 (line in Coconut source)
                    return _coconut_tail_call_of(Gen.__pure__)(None)  #262 (line in Coconut source)

        if not _coconut_match_check_0:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #263 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                args = _coconut_sentinel  #263 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #263 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #263 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_5  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_0 = True  #263 (line in Coconut source)
            if _coconut_match_check_0:  #263 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #263 (line in Coconut source)
                    args = _coconut_match_set_name_args  #263 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
            if _coconut_match_check_0:  #263 (line in Coconut source)

                    return _coconut_tail_call_of(oneof)([arbitrary(a) for a in args])  #263 (line in Coconut source)


        if not _coconut_match_check_0:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #265 (line in Coconut source)
            _coconut_match_temp_6 = False  #265 (line in Coconut source)
            _coconut_match_set_name_elem_tp = _coconut_sentinel  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                elem_tp = _coconut_sentinel  #265 (line in Coconut source)
            if _coconut_match_args_len == 3:  #265 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #265 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #265 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[1] == Ellipsis):  #265 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)  #265 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_7[0]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_0 = True  #265 (line in Coconut source)
            if _coconut_match_check_0:  #265 (line in Coconut source)
                if _coconut_match_set_name_elem_tp is not _coconut_sentinel:  #265 (line in Coconut source)
                    elem_tp = _coconut_match_set_name_elem_tp  #265 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_6):  #265 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #265 (line in Coconut source)

            if _coconut_match_check_0:  #265 (line in Coconut source)

                    return (fmap)(tuple, listOf(arbitrary(elem_tp)))  #265 (line in Coconut source)

        if not _coconut_match_check_0:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #266 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #266 (line in Coconut source)
                args = _coconut_sentinel  #266 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #266 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #266 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #266 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_8  #266 (line in Coconut source)
                    if not _coconut_match_kwargs:  #266 (line in Coconut source)
                        _coconut_match_check_0 = True  #266 (line in Coconut source)
            if _coconut_match_check_0:  #266 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #266 (line in Coconut source)
                    args = _coconut_match_set_name_args  #266 (line in Coconut source)

            if _coconut_match_check_0:  #266 (line in Coconut source)

                    return _coconut_tail_call_of(Gen)(lambda n, r: tuple((arbitrary(a).run(n, r) for a in args)))  #266 (line in Coconut source)

        if not _coconut_match_check_0:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #267 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #267 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #267 (line in Coconut source)
                origin = _coconut_sentinel  #267 (line in Coconut source)
                args = _coconut_sentinel  #267 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #267 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #267 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #267 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_9  #267 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_10  #267 (line in Coconut source)
                if not _coconut_match_kwargs:  #267 (line in Coconut source)
                    _coconut_match_check_0 = True  #267 (line in Coconut source)
            if _coconut_match_check_0:  #267 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #267 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #267 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #267 (line in Coconut source)
                    args = _coconut_match_set_name_args  #267 (line in Coconut source)
            if _coconut_match_check_0 and not (origin in (list, _abc.Sequence, _abc.Iterable)):  #267 (line in Coconut source)
                _coconut_match_check_0 = False  #267 (line in Coconut source)

            if _coconut_match_check_0:  #267 (line in Coconut source)

                    if TYPE_CHECKING:  #267 (line in Coconut source)
                        assert origin in (list, _abc.Sequence, _abc.Iterable)  #267 (line in Coconut source)
                    return _coconut_tail_call_of(listOf)(arbitrary(args[0] if args else int))  #267 (line in Coconut source)

        if not _coconut_match_check_0:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #270 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #270 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #270 (line in Coconut source)
                origin = _coconut_sentinel  #270 (line in Coconut source)
                args = _coconut_sentinel  #270 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #270 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #270 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #270 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_11  #270 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_12  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_0 = True  #270 (line in Coconut source)
            if _coconut_match_check_0:  #270 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #270 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #270 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #270 (line in Coconut source)
                    args = _coconut_match_set_name_args  #270 (line in Coconut source)
            if _coconut_match_check_0 and not (origin in (frozenset, set, _abc.Set)):  #270 (line in Coconut source)
                _coconut_match_check_0 = False  #270 (line in Coconut source)

            if _coconut_match_check_0:  #270 (line in Coconut source)

                    if TYPE_CHECKING:  #270 (line in Coconut source)
                        assert origin in (frozenset, set, _abc.Set)  #270 (line in Coconut source)
                    return (fmap)(origin if origin in (frozenset, set) else frozenset, listOf(arbitrary(args[0] if args else int)))  #270 (line in Coconut source)

        if not _coconut_match_check_0:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #273 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #273 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #273 (line in Coconut source)
                origin = _coconut_sentinel  #273 (line in Coconut source)
                args = _coconut_sentinel  #273 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #273 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #273 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #273 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_13  #273 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_14  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_0 = True  #273 (line in Coconut source)
            if _coconut_match_check_0:  #273 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #273 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #273 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #273 (line in Coconut source)
                    args = _coconut_match_set_name_args  #273 (line in Coconut source)
            if _coconut_match_check_0 and not (origin in (dict, _abc.Mapping)):  #273 (line in Coconut source)
                _coconut_match_check_0 = False  #273 (line in Coconut source)

            if _coconut_match_check_0:  #273 (line in Coconut source)

                    if TYPE_CHECKING:  #273 (line in Coconut source)
                        assert origin in (dict, _abc.Mapping)  #273 (line in Coconut source)
                    return ((fmap)(dict, listOf(arbitrary(tuple[args] if args else tuple[int, int]))))  #273 (line in Coconut source)

        if not _coconut_match_check_0:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #276 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #276 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
                origin = _coconut_sentinel  #276 (line in Coconut source)
                args = _coconut_sentinel  #276 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #276 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #276 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_15  #276 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_16  #276 (line in Coconut source)
                if not _coconut_match_kwargs:  #276 (line in Coconut source)
                    _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #276 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #276 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #276 (line in Coconut source)
                    args = _coconut_match_set_name_args  #276 (line in Coconut source)
            if _coconut_match_check_0 and not (origin is Maybe or origin is Just):  #276 (line in Coconut source)
                _coconut_match_check_0 = False  #276 (line in Coconut source)

            if _coconut_match_check_0:  #276 (line in Coconut source)

                    if TYPE_CHECKING:  #276 (line in Coconut source)
                        assert origin is Maybe or origin is Just  #276 (line in Coconut source)
                    return _coconut_tail_call_of(frequency)([(1, Gen.__pure__(nothing)), (3, (fmap)(Just, arbitrary(args[0] if args else int)))])  #276 (line in Coconut source)

        if not _coconut_match_check_0:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #279 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                args = _coconut_sentinel  #279 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #279 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #279 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #279 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_17  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_match_check_0:  #279 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #279 (line in Coconut source)
                    args = _coconut_match_set_name_args  #279 (line in Coconut source)

            if _coconut_match_check_0:  #279 (line in Coconut source)

                    return _coconut_tail_call_of(oneof)([(fmap)(Left, arbitrary(args[0] if args else int)), (fmap)(Right, arbitrary(args[1] if len(args) > 1 else int))])  #279 (line in Coconut source)

        if not _coconut_match_check_0:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #285 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #285 (line in Coconut source)
                origin = _coconut_sentinel  #285 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #285 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #285 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_18  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_0 = True  #285 (line in Coconut source)
            if _coconut_match_check_0:  #285 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #285 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #285 (line in Coconut source)
            if _coconut_match_check_0 and not ((hasattr)(origin, "_fields")):  #285 (line in Coconut source)
                _coconut_match_check_0 = False  #285 (line in Coconut source)

            if _coconut_match_check_0:  #285 (line in Coconut source)

                    if TYPE_CHECKING:  #285 (line in Coconut source)
                        assert (hasattr)(origin, "_fields")  #285 (line in Coconut source)
                    return _coconut_tail_call_of(_arbitrary_data)(origin)  #285 (line in Coconut source)

        if not _coconut_match_check_0:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #286 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #286 (line in Coconut source)
            if TYPE_CHECKING:  #286 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #286 (line in Coconut source)
                tp = _coconut_sentinel  #286 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #286 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_19  #286 (line in Coconut source)
                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                    _coconut_match_check_0 = True  #286 (line in Coconut source)
            if _coconut_match_check_0:  #286 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #286 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #286 (line in Coconut source)

            if _coconut_match_check_0:  #286 (line in Coconut source)

                    raise TypeError("no Arbitrary instance for " + repr(tp))  #287 (line in Coconut source)



        if _coconut_match_check_0 is False:  #254 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary_as:', _coconut_match_args)  #254 (line in Coconut source)




@_coconut_tco  #290 (line in Coconut source)
def vector(tp: T.Any, k: int) -> Gen:  #290 (line in Coconut source)
    """
    vector :: Arbitrary a => Int -> Gen [a]
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(vectorOf)(k, arbitrary(tp))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #290 (line in Coconut source)


def _quot2(i: int) -> int:  #297 (line in Coconut source)
    return -(-i // 2) if i < 0 else i // 2  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quot2)  #297 (line in Coconut source)


def shrinkIntegral(x: int) -> _coconut.typing.Iterable[int]:  #301 (line in Coconut source)
    """
    shrinkIntegral :: Integral a => a -> [a]
    -- shrinkIntegral(100) == [0, 50, 75, 88, 94, 97, 99]
    """  #305 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: (x - i for i in (takewhile)(_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()), iterate(_quot2, x))))))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkIntegral)  #301 (line in Coconut source)


def _shrink_float(x: float) -> _coconut.typing.Iterable[float]:  #309 (line in Coconut source)
    _coconut_where_candidates_0 = (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((-x,) if x < 0 else ()), lambda: ((0.0, float(int(x))) if x != int(x) else (0.0,)), lambda: (x / 2**k for k in range(1, 8))))))  #311 (line in Coconut source)


    return (y for y in _coconut_where_candidates_0 if abs(y) < abs(x) or (abs(y) == abs(x) and y > x))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_float)  #309 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def _single(xs: T.Any, y: T.Any) -> T.Any:  #318 (line in Coconut source)
    if (isinstance)(xs, str):  #319 (line in Coconut source)
        return y  #319 (line in Coconut source)
    return _coconut_tail_call_of(type(xs))((y,))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #318 (line in Coconut source)


def shrinkList(shrink_elem: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #322 (line in Coconut source)
    """
    shrinkList :: (a -> [a]) -> [a] -> [[a]]
    -- first removes chunks of elements (all of them, then halves, ...),
    --  then shrinks each element (works on strs and tuples too)
    """  #327 (line in Coconut source)
    _coconut_where_n_0 = len(xs)  #329 (line in Coconut source)
    _coconut_where_removals_0 = (xs[:i] + xs[i + k:] for k in (takewhile)(_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()), iterate(_quot2, _coconut_where_n_0)) for i in range(0, _coconut_where_n_0 - k + 1, k))  #330 (line in Coconut source)
    _coconut_where_shrunk_elems_0 = (xs[:i] + _single(xs, y) + xs[i + 1:] for i, x in enumerate(xs) for y in shrink_elem(x))  #335 (line in Coconut source)


    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_removals_0), _coconut_eager_thunk(lambda: _coconut_where_shrunk_elems_0))))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrinkList)  #322 (line in Coconut source)


def _shrink_tuple(shrinkers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]])], xs: T.Tuple[T.Any, ...]) -> T.Iterator[T.Any]:  #342 (line in Coconut source)
    return (xs[:i] + (y,) + xs[i + 1:] for i, (x, shr) in enumerate(zip(xs, shrinkers)) for y in shr(x))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_tuple)  #342 (line in Coconut source)


def shrink(tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #348 (line in Coconut source)
    """
    shrink :: Arbitrary a => a -> [a]
    -- smaller values than x of type tp, simplest first
    """  #352 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #354 (line in Coconut source)


    return _shrink_as(_coconut_where_origin_1, _coconut_where_args_1, x)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shrink)  #348 (line in Coconut source)


if TYPE_CHECKING:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    def _shrink_as(origin: T.Any, args: T.Tuple[T.Any, ...], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #357 (line in Coconut source)
        """shrink, given tp's origin and args."""  #357 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    @_coconut_mark_as_match  #358 (line in Coconut source)
    def _shrink_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)
        """shrink, given tp's origin and args."""  #357 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #357 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #357 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #357 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #357 (line in Coconut source)
        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #357 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #357 (line in Coconut source)
        if not _coconut_match_check_1:  #360 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #360 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #360 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                args = _coconut_sentinel  #360 (line in Coconut source)
                x = _coconut_sentinel  #360 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #360 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #360 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_20  #360 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #360 (line in Coconut source)
                if not _coconut_match_kwargs:  #360 (line in Coconut source)
                    _coconut_match_check_1 = True  #360 (line in Coconut source)
            if _coconut_match_check_1:  #360 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #360 (line in Coconut source)
                    args = _coconut_match_set_name_args  #360 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #360 (line in Coconut source)
                    x = _coconut_match_set_name_x  #360 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(x, "__shrink__")):  #360 (line in Coconut source)
                _coconut_match_check_1 = False  #360 (line in Coconut source)

            if _coconut_match_check_1:  #360 (line in Coconut source)

                    if TYPE_CHECKING:  #360 (line in Coconut source)
                        assert (hasattr)(x, "__shrink__")  #360 (line in Coconut source)
                    return _coconut_tail_call_of(x.__shrink__)(*args)  #360 (line in Coconut source)

        if not _coconut_match_check_1:  #361 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #361 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #361 (line in Coconut source)
                x = _coconut_sentinel  #361 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #361 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #361 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #361 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #361 (line in Coconut source)
                    if not _coconut_match_kwargs:  #361 (line in Coconut source)
                        _coconut_match_check_1 = True  #361 (line in Coconut source)
            if _coconut_match_check_1:  #361 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #361 (line in Coconut source)
                    x = _coconut_match_set_name_x  #361 (line in Coconut source)

            if _coconut_match_check_1:  #361 (line in Coconut source)

                    return [False,] if x else []  #361 (line in Coconut source)

        if not _coconut_match_check_1:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #362 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #362 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #362 (line in Coconut source)
            if TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #362 (line in Coconut source)
                origin = _coconut_sentinel  #362 (line in Coconut source)
                x = _coconut_sentinel  #362 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #362 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #362 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #362 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_23  #362 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #362 (line in Coconut source)
                if not _coconut_match_kwargs:  #362 (line in Coconut source)
                    _coconut_match_check_1 = True  #362 (line in Coconut source)
            if _coconut_match_check_1:  #362 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #362 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #362 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #362 (line in Coconut source)
                    x = _coconut_match_set_name_x  #362 (line in Coconut source)
            if _coconut_match_check_1 and not (origin is int or origin is T.Any and (isinstance)(x, int)):  #362 (line in Coconut source)
                _coconut_match_check_1 = False  #362 (line in Coconut source)

            if _coconut_match_check_1:  #362 (line in Coconut source)

                    if TYPE_CHECKING:  #362 (line in Coconut source)
                        assert origin is int or origin is T.Any and (isinstance)(x, int)  #362 (line in Coconut source)
                    if (isinstance)(x, bool):  #362 (line in Coconut source)
                        return []  #362 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkIntegral)(x)  #362 (line in Coconut source)

        if not _coconut_match_check_1:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #365 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #365 (line in Coconut source)
                x = _coconut_sentinel  #365 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                if _coconut_match_args[0] == float:  #365 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #365 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #365 (line in Coconut source)
                    if not _coconut_match_kwargs:  #365 (line in Coconut source)
                        _coconut_match_check_1 = True  #365 (line in Coconut source)
            if _coconut_match_check_1:  #365 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #365 (line in Coconut source)
                    x = _coconut_match_set_name_x  #365 (line in Coconut source)

            if _coconut_match_check_1:  #365 (line in Coconut source)

                    return _coconut_tail_call_of(_shrink_float)(x)  #365 (line in Coconut source)

        if not _coconut_match_check_1:  #366 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #366 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #366 (line in Coconut source)
            if TYPE_CHECKING:  #366 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #366 (line in Coconut source)
                x = _coconut_sentinel  #366 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                if _coconut_match_args[0] == str:  #366 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #366 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #366 (line in Coconut source)
                    if not _coconut_match_kwargs:  #366 (line in Coconut source)
                        _coconut_match_check_1 = True  #366 (line in Coconut source)
            if _coconut_match_check_1:  #366 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #366 (line in Coconut source)
                    x = _coconut_match_set_name_x  #366 (line in Coconut source)

            if _coconut_match_check_1:  #366 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(lambda c: ["a",] if c != "a" else [], x)  #366 (line in Coconut source)

        if not _coconut_match_check_1:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #367 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #367 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #367 (line in Coconut source)
                args = _coconut_sentinel  #367 (line in Coconut source)
                x = _coconut_sentinel  #367 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #367 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #367 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #367 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #367 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_27  #367 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #367 (line in Coconut source)
                    if not _coconut_match_kwargs:  #367 (line in Coconut source)
                        _coconut_match_check_1 = True  #367 (line in Coconut source)
            if _coconut_match_check_1:  #367 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #367 (line in Coconut source)
                    args = _coconut_match_set_name_args  #367 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #367 (line in Coconut source)
                    x = _coconut_match_set_name_x  #367 (line in Coconut source)
# a homogeneous tuple, T.Tuple[A, ...]
            if _coconut_match_check_1:  #367 (line in Coconut source)

                    return next((shrink(a, x) for a in args if _matches(a, x)), [])  #367 (line in Coconut source)


        if not _coconut_match_check_1:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #369 (line in Coconut source)
            _coconut_match_temp_29 = False  #369 (line in Coconut source)
            _coconut_match_set_name_elem_tp = _coconut_sentinel  #369 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #369 (line in Coconut source)
            if TYPE_CHECKING:  #369 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #369 (line in Coconut source)
                elem_tp = _coconut_sentinel  #369 (line in Coconut source)
                x = _coconut_sentinel  #369 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #369 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #369 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #369 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_30, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_30) == 2) and (_coconut_match_temp_30[1] == Ellipsis):  #369 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)  #369 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_30[0]  #369 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_1 = True  #369 (line in Coconut source)
            if _coconut_match_check_1:  #369 (line in Coconut source)
                if _coconut_match_set_name_elem_tp is not _coconut_sentinel:  #369 (line in Coconut source)
                    elem_tp = _coconut_match_set_name_elem_tp  #369 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #369 (line in Coconut source)
                    x = _coconut_match_set_name_x  #369 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_29):  #369 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shrink_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #369 (line in Coconut source)

            if _coconut_match_check_1:  #369 (line in Coconut source)

                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, elem_tp), x)  #369 (line in Coconut source)

        if not _coconut_match_check_1:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #370 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #370 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #370 (line in Coconut source)
            if TYPE_CHECKING:  #370 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #370 (line in Coconut source)
                args = _coconut_sentinel  #370 (line in Coconut source)
                x = _coconut_sentinel  #370 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #370 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #370 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #370 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #370 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_32  #370 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33  #370 (line in Coconut source)
                    if not _coconut_match_kwargs:  #370 (line in Coconut source)
                        _coconut_match_check_1 = True  #370 (line in Coconut source)
            if _coconut_match_check_1:  #370 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #370 (line in Coconut source)
                    args = _coconut_match_set_name_args  #370 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #370 (line in Coconut source)
                    x = _coconut_match_set_name_x  #370 (line in Coconut source)

            if _coconut_match_check_1:  #370 (line in Coconut source)

                    return _coconut_tail_call_of(_shrink_tuple)([_coconut_partial(shrink, a) for a in args], x)  #370 (line in Coconut source)

        if not _coconut_match_check_1:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #371 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #371 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #371 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #371 (line in Coconut source)
            if TYPE_CHECKING:  #371 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #371 (line in Coconut source)
                origin = _coconut_sentinel  #371 (line in Coconut source)
                args = _coconut_sentinel  #371 (line in Coconut source)
                x = _coconut_sentinel  #371 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #371 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #371 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #371 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_34  #371 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_35  #371 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #371 (line in Coconut source)
                if not _coconut_match_kwargs:  #371 (line in Coconut source)
                    _coconut_match_check_1 = True  #371 (line in Coconut source)
            if _coconut_match_check_1:  #371 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #371 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #371 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #371 (line in Coconut source)
                    args = _coconut_match_set_name_args  #371 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #371 (line in Coconut source)
                    x = _coconut_match_set_name_x  #371 (line in Coconut source)
            if _coconut_match_check_1 and not (origin in (list, _abc.Sequence, _abc.Iterable)):  #371 (line in Coconut source)
                _coconut_match_check_1 = False  #371 (line in Coconut source)

            if _coconut_match_check_1:  #371 (line in Coconut source)

                    if TYPE_CHECKING:  #371 (line in Coconut source)
                        assert origin in (list, _abc.Sequence, _abc.Iterable)  #371 (line in Coconut source)
                    return _coconut_tail_call_of(shrinkList)(_coconut_partial(shrink, args[0] if args else int), x)  #371 (line in Coconut source)

        if not _coconut_match_check_1:  #374 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #374 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #374 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #374 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #374 (line in Coconut source)
                origin = _coconut_sentinel  #374 (line in Coconut source)
                args = _coconut_sentinel  #374 (line in Coconut source)
                x = _coconut_sentinel  #374 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #374 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #374 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #374 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #374 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_37  #374 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_38  #374 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #374 (line in Coconut source)
                if not _coconut_match_kwargs:  #374 (line in Coconut source)
                    _coconut_match_check_1 = True  #374 (line in Coconut source)
            if _coconut_match_check_1:  #374 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #374 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #374 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #374 (line in Coconut source)
                    args = _coconut_match_set_name_args  #374 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #374 (line in Coconut source)
                    x = _coconut_match_set_name_x  #374 (line in Coconut source)
            if _coconut_match_check_1 and not (origin in (frozenset, set, _abc.Set)):  #374 (line in Coconut source)
                _coconut_match_check_1 = False  #374 (line in Coconut source)

            if _coconut_match_check_1:  #374 (line in Coconut source)

                    if TYPE_CHECKING:  #374 (line in Coconut source)
                        assert origin in (frozenset, set, _abc.Set)  #374 (line in Coconut source)
                    return ((fmap)(type(x), shrinkList(_coconut_partial(shrink, args[0] if args else int), sorted(x, key=repr))))  #374 (line in Coconut source)

        if not _coconut_match_check_1:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #377 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #377 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #377 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #377 (line in Coconut source)
            if TYPE_CHECKING:  #377 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #377 (line in Coconut source)
                origin = _coconut_sentinel  #377 (line in Coconut source)
                args = _coconut_sentinel  #377 (line in Coconut source)
                x = _coconut_sentinel  #377 (line in Coconut source)
            if (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #377 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #377 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #377 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #377 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_40  #377 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_41  #377 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #377 (line in Coconut source)
                if not _coconut_match_kwargs:  #377 (line in Coconut source)
                    _coconut_match_check_1 = True  #377 (line in Coconut source)
            if _coconut_match_check_1:  #377 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #377 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #377 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #377 (line in Coconut source)
                    args = _coconut_match_set_name_args  #377 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #377 (line in Coconut source)
                    x = _coconut_match_set_name_x  #377 (line in Coconut source)
            if _coconut_match_check_1 and not (origin in (dict, _abc.Mapping)):  #377 (line in Coconut source)
                _coconut_match_check_1 = False  #377 (line in Coconut source)

            if _coconut_match_check_1:  #377 (line in Coconut source)

                    if TYPE_CHECKING:  #377 (line in Coconut source)
                        assert origin in (dict, _abc.Mapping)  #377 (line in Coconut source)
                    return ((fmap)(dict, shrinkList(_coconut_partial(shrink, tuple[args] if args else tuple[int, int]), list(x.items()))))  #377 (line in Coconut source)

        if not _coconut_match_check_1:  #380 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs_store) and ("args" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[2], Just)):  #380 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #380 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #380 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #380 (line in Coconut source)
                if TYPE_CHECKING:  #380 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #380 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_sentinel  #380 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_sentinel  #380 (line in Coconut source)
                    _coconut_match_temp_45 = False  # type: _coconut.bool  #380 (line in Coconut source)
                    origin = _coconut_sentinel  #380 (line in Coconut source)
                    args = _coconut_sentinel  #380 (line in Coconut source)
                    y = _coconut_sentinel  #380 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #380 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #380 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #380 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[2]  #380 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_46  #380 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_47  #380 (line in Coconut source)
                    _coconut_match_temp_48 = Just  #380 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_43, _coconut_match_temp_48)):  #380 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut.getattr(_coconut_match_temp_48, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_48)  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_1 = True  #380 (line in Coconut source)
                if _coconut_match_check_1:  #380 (line in Coconut source)
                    _coconut_match_check_1 = False  #380 (line in Coconut source)
                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #380 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #380 (line in Coconut source)
                        if _coconut_match_temp_44:  #380 (line in Coconut source)
                            if TYPE_CHECKING:  #380 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_temp_43  #380 (line in Coconut source)
                            else:  #380 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_tuple_getitem(_coconut_match_temp_43, _coconut_all_fields)  #380 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_49) >= 1:  #380 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_49[0]  #380 (line in Coconut source)
                                _coconut_match_temp_50 = (_coconut.len(_coconut_match_temp_49) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_49) <= _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_43, "_coconut_data_defaults", {}) and _coconut_match_temp_49[i] == _coconut.getattr(_coconut_match_temp_43, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_43, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_43, "__match_args__") else _coconut.len(_coconut_match_temp_49) == 1  #380 (line in Coconut source)
                                if _coconut_match_temp_50:  #380 (line in Coconut source)
                                    _coconut_match_check_1 = True  #380 (line in Coconut source)
                        if _coconut_match_check_1:  #380 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #380 (line in Coconut source)
                                y = _coconut_match_set_name_y  #380 (line in Coconut source)

                    if not _coconut_match_check_1:  #380 (line in Coconut source)
                        if not _coconut_match_temp_44:  #380 (line in Coconut source)
                            if TYPE_CHECKING:  #380 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_43, Just)  #380 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_self_match(Just, _coconut_match_temp_43)  #380 (line in Coconut source)
                            else:  #380 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_self_match(Just, _coconut_match_temp_43)  #380 (line in Coconut source)
                            _coconut_match_check_1 = True  #380 (line in Coconut source)
                        if _coconut_match_check_1:  #380 (line in Coconut source)
                            _coconut_match_check_1 = False  #380 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #380 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #380 (line in Coconut source)
                                if _coconut_match_temp_45:  #380 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_43  #380 (line in Coconut source)
                                    _coconut_match_check_1 = True  #380 (line in Coconut source)
                                if _coconut_match_check_1:  #380 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #380 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #380 (line in Coconut source)

                            if not _coconut_match_check_1:  #380 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_sentinel  #380 (line in Coconut source)
                                if not _coconut_match_temp_45:  #380 (line in Coconut source)
                                    _coconut_match_temp_51 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #380 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_51) is not _coconut.tuple:  #380 (line in Coconut source)
                                        raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #380 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_51) < 1:  #380 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_51),))  #380 (line in Coconut source)
                                    _coconut_match_temp_52 = _coconut.getattr(_coconut_match_temp_43, _coconut_match_temp_51[0], _coconut_sentinel)  #380 (line in Coconut source)
                                    if _coconut_match_temp_52 is not _coconut_sentinel:  #380 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_52  #380 (line in Coconut source)
                                        _coconut_match_check_1 = True  #380 (line in Coconut source)
                                if _coconut_match_check_1:  #380 (line in Coconut source)
                                    if _coconut_match_set_name_y is not _coconut_sentinel:  #380 (line in Coconut source)
                                        y = _coconut_match_set_name_y  #380 (line in Coconut source)




                if _coconut_match_check_1:  #380 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #380 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #380 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #380 (line in Coconut source)
                        args = _coconut_match_set_name_args  #380 (line in Coconut source)
                if _coconut_match_check_1 and not (origin is Maybe or origin is Just):  #380 (line in Coconut source)
                    _coconut_match_check_1 = False  #380 (line in Coconut source)

            if _coconut_match_check_1:  #380 (line in Coconut source)

                    if TYPE_CHECKING:  #380 (line in Coconut source)
                        assert origin is Maybe or origin is Just  #380 (line in Coconut source)
                    return [nothing,] + [Just(z) for z in shrink(args[0] if args else int, y)]  #380 (line in Coconut source)

        if not _coconut_match_check_1:  #383 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #383 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #383 (line in Coconut source)
            if TYPE_CHECKING:  #383 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #383 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_sentinel  #383 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_sentinel  #383 (line in Coconut source)
                _coconut_match_temp_55 = False  # type: _coconut.bool  #383 (line in Coconut source)
                args = _coconut_sentinel  #383 (line in Coconut source)
                l = _coconut_sentinel  #383 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #383 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #383 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #383 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2]  #383 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_56  #383 (line in Coconut source)
                    _coconut_match_temp_57 = Left  #383 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_53, _coconut_match_temp_57)):  #383 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut.getattr(_coconut_match_temp_57, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_57)  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_1 = True  #383 (line in Coconut source)
            if _coconut_match_check_1:  #383 (line in Coconut source)
                _coconut_match_check_1 = False  #383 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #383 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #383 (line in Coconut source)
                    if _coconut_match_temp_54:  #383 (line in Coconut source)
                        if TYPE_CHECKING:  #383 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_temp_53  #383 (line in Coconut source)
                        else:  #383 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_tuple_getitem(_coconut_match_temp_53, _coconut_all_fields)  #383 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_58) >= 1:  #383 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_58[0]  #383 (line in Coconut source)
                            _coconut_match_temp_59 = (_coconut.len(_coconut_match_temp_58) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_53, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_58) <= _coconut.len(_coconut.getattr(_coconut_match_temp_53, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_53, "_coconut_data_defaults", {}) and _coconut_match_temp_58[i] == _coconut.getattr(_coconut_match_temp_53, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_53, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_53, "__match_args__") else _coconut.len(_coconut_match_temp_58) == 1  #383 (line in Coconut source)
                            if _coconut_match_temp_59:  #383 (line in Coconut source)
                                _coconut_match_check_1 = True  #383 (line in Coconut source)
                    if _coconut_match_check_1:  #383 (line in Coconut source)
                        if _coconut_match_set_name_l is not _coconut_sentinel:  #383 (line in Coconut source)
                            l = _coconut_match_set_name_l  #383 (line in Coconut source)

                if not _coconut_match_check_1:  #383 (line in Coconut source)
                    if not _coconut_match_temp_54:  #383 (line in Coconut source)
                        if TYPE_CHECKING:  #383 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_53, Left)  #383 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_self_match(Left, _coconut_match_temp_53)  #383 (line in Coconut source)
                        else:  #383 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_self_match(Left, _coconut_match_temp_53)  #383 (line in Coconut source)
                        _coconut_match_check_1 = True  #383 (line in Coconut source)
                    if _coconut_match_check_1:  #383 (line in Coconut source)
                        _coconut_match_check_1 = False  #383 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #383 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_sentinel  #383 (line in Coconut source)
                            if _coconut_match_temp_55:  #383 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_match_temp_53  #383 (line in Coconut source)
                                _coconut_match_check_1 = True  #383 (line in Coconut source)
                            if _coconut_match_check_1:  #383 (line in Coconut source)
                                if _coconut_match_set_name_l is not _coconut_sentinel:  #383 (line in Coconut source)
                                    l = _coconut_match_set_name_l  #383 (line in Coconut source)

                        if not _coconut_match_check_1:  #383 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_sentinel  #383 (line in Coconut source)
                            if not _coconut_match_temp_55:  #383 (line in Coconut source)
                                _coconut_match_temp_60 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #383 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_60) is not _coconut.tuple:  #383 (line in Coconut source)
                                    raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #383 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_60) < 1:  #383 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_60),))  #383 (line in Coconut source)
                                _coconut_match_temp_61 = _coconut.getattr(_coconut_match_temp_53, _coconut_match_temp_60[0], _coconut_sentinel)  #383 (line in Coconut source)
                                if _coconut_match_temp_61 is not _coconut_sentinel:  #383 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_match_temp_61  #383 (line in Coconut source)
                                    _coconut_match_check_1 = True  #383 (line in Coconut source)
                            if _coconut_match_check_1:  #383 (line in Coconut source)
                                if _coconut_match_set_name_l is not _coconut_sentinel:  #383 (line in Coconut source)
                                    l = _coconut_match_set_name_l  #383 (line in Coconut source)




            if _coconut_match_check_1:  #383 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #383 (line in Coconut source)
                    args = _coconut_match_set_name_args  #383 (line in Coconut source)

            if _coconut_match_check_1:  #383 (line in Coconut source)

                    return [Left(z) for z in shrink(args[0] if args else int, l)]  #383 (line in Coconut source)

        if not _coconut_match_check_1:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #384 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #384 (line in Coconut source)
            if TYPE_CHECKING:  #384 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #384 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_sentinel  #384 (line in Coconut source)
                _coconut_match_temp_64 = False  # type: _coconut.bool  #384 (line in Coconut source)
                args = _coconut_sentinel  #384 (line in Coconut source)
                r = _coconut_sentinel  #384 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #384 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #384 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #384 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[2]  #384 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_65  #384 (line in Coconut source)
                    _coconut_match_temp_66 = Right  #384 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_62, _coconut_match_temp_66)):  #384 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut.getattr(_coconut_match_temp_66, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_66)  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_1 = True  #384 (line in Coconut source)
            if _coconut_match_check_1:  #384 (line in Coconut source)
                _coconut_match_check_1 = False  #384 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #384 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #384 (line in Coconut source)
                    if _coconut_match_temp_63:  #384 (line in Coconut source)
                        if TYPE_CHECKING:  #384 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_temp_62  #384 (line in Coconut source)
                        else:  #384 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_tuple_getitem(_coconut_match_temp_62, _coconut_all_fields)  #384 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_67) >= 1:  #384 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_67[0]  #384 (line in Coconut source)
                            _coconut_match_temp_68 = (_coconut.len(_coconut_match_temp_67) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_62, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_67) <= _coconut.len(_coconut.getattr(_coconut_match_temp_62, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_62, "_coconut_data_defaults", {}) and _coconut_match_temp_67[i] == _coconut.getattr(_coconut_match_temp_62, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_62, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_62, "__match_args__") else _coconut.len(_coconut_match_temp_67) == 1  #384 (line in Coconut source)
                            if _coconut_match_temp_68:  #384 (line in Coconut source)
                                _coconut_match_check_1 = True  #384 (line in Coconut source)
                    if _coconut_match_check_1:  #384 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #384 (line in Coconut source)
                            r = _coconut_match_set_name_r  #384 (line in Coconut source)

                if not _coconut_match_check_1:  #384 (line in Coconut source)
                    if not _coconut_match_temp_63:  #384 (line in Coconut source)
                        if TYPE_CHECKING:  #384 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_62, Right)  #384 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_self_match(Right, _coconut_match_temp_62)  #384 (line in Coconut source)
                        else:  #384 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_self_match(Right, _coconut_match_temp_62)  #384 (line in Coconut source)
                        _coconut_match_check_1 = True  #384 (line in Coconut source)
                    if _coconut_match_check_1:  #384 (line in Coconut source)
                        _coconut_match_check_1 = False  #384 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #384 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #384 (line in Coconut source)
                            if _coconut_match_temp_64:  #384 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_62  #384 (line in Coconut source)
                                _coconut_match_check_1 = True  #384 (line in Coconut source)
                            if _coconut_match_check_1:  #384 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #384 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #384 (line in Coconut source)

                        if not _coconut_match_check_1:  #384 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #384 (line in Coconut source)
                            if not _coconut_match_temp_64:  #384 (line in Coconut source)
                                _coconut_match_temp_69 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #384 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_69) is not _coconut.tuple:  #384 (line in Coconut source)
                                    raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #384 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_69) < 1:  #384 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_69),))  #384 (line in Coconut source)
                                _coconut_match_temp_70 = _coconut.getattr(_coconut_match_temp_62, _coconut_match_temp_69[0], _coconut_sentinel)  #384 (line in Coconut source)
                                if _coconut_match_temp_70 is not _coconut_sentinel:  #384 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_70  #384 (line in Coconut source)
                                    _coconut_match_check_1 = True  #384 (line in Coconut source)
                            if _coconut_match_check_1:  #384 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #384 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #384 (line in Coconut source)




            if _coconut_match_check_1:  #384 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #384 (line in Coconut source)
                    args = _coconut_match_set_name_args  #384 (line in Coconut source)

            if _coconut_match_check_1:  #384 (line in Coconut source)

                    return [Right(z) for z in shrink(args[1] if len(args) > 1 else int, r)]  #384 (line in Coconut source)

        if not _coconut_match_check_1:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #385 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #385 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #385 (line in Coconut source)
                origin = _coconut_sentinel  #385 (line in Coconut source)
                x = _coconut_sentinel  #385 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #385 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #385 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_71  #385 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_72  #385 (line in Coconut source)
                if not _coconut_match_kwargs:  #385 (line in Coconut source)
                    _coconut_match_check_1 = True  #385 (line in Coconut source)
            if _coconut_match_check_1:  #385 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #385 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #385 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #385 (line in Coconut source)
                    x = _coconut_match_set_name_x  #385 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(origin, "_fields") and (isinstance)(x, origin)):  #385 (line in Coconut source)
                _coconut_match_check_1 = False  #385 (line in Coconut source)

            if _coconut_match_check_1:  #385 (line in Coconut source)

                    if TYPE_CHECKING:  #385 (line in Coconut source)
                        assert (hasattr)(origin, "_fields") and (isinstance)(x, origin)  #385 (line in Coconut source)
                    return ((fmap)(lambda xs: T.cast(T.Any, origin)(*xs), _shrink_tuple([_coconut_partial(shrink, a) for a in _data_fields(origin)], tuple(x))))  #385 (line in Coconut source)

        if not _coconut_match_check_1:  #388 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #388 (line in Coconut source)
            if _coconut_match_args_len == 3:  #388 (line in Coconut source)
                if not _coconut_match_kwargs:  #388 (line in Coconut source)
                    _coconut_match_check_1 = True  #388 (line in Coconut source)

            if _coconut_match_check_1:  #388 (line in Coconut source)

                    return []  #388 (line in Coconut source)



        if _coconut_match_check_1 is False:  #357 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shrink_as:', _coconut_match_args)  #357 (line in Coconut source)




def _matches(tp: T.Any, x: T.Any) -> bool:  #391 (line in Coconut source)
    return x is None if tp is None or tp is type(None) else (isinstance)(x, type_parts(tp)[0])  #392 (line in Coconut source)


# Modifiers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #391 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #398 (line in Coconut source)
if TYPE_CHECKING:  #398 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #398 (line in Coconut source)
        __match_args__ = ('getPositive',)  #398 (line in Coconut source)
        def __new__(cls, getPositive: '_coconut_typevar_A_0'):  #398 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #398 (line in Coconut source)
        @_coconut.property  #398 (line in Coconut source)
        def getPositive(self) -> '_coconut_typevar_A_0':  #398 (line in Coconut source)
            raise _coconut.NotImplementedError()  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    class _coconut_data_fields_Positive(_coconut.typing.NamedTuple("Positive", [("getPositive", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #398 (line in Coconut source)
        __slots__ = ()  #398 (line in Coconut source)
class Positive(_coconut_data_fields_Positive[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #398 (line in Coconut source)
    """
    newtype Positive a = Positive {getPositive :: a}
    -- arbitrary(Positive[int]) generates numbers > 0
    """  #402 (line in Coconut source)

    __slots__ = ()  #398 (line in Coconut source)
    _coconut_is_data = True  #398 (line in Coconut source)
    __match_args__ = ('getPositive',)  #398 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #398 (line in Coconut source)
    def __eq__(self, other):  #398 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #398 (line in Coconut source)
    def __hash__(self):  #398 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #398 (line in Coconut source)
    if not TYPE_CHECKING:  #398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #398 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPositive,) = _coconut.data_field_getters(1)  #398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #398 (line in Coconut source)

    @classmethod  #404 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #405 (line in Coconut source)
        return (fmap)(Positive, suchThat((fmap)(abs, arbitrary(tp)), (_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))))  #406 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[Positive]:  #408 (line in Coconut source)
        return (Positive(y) for y in shrink(tp, self.getPositive) if y > 0)  #409 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #412 (line in Coconut source)
if TYPE_CHECKING:  #412 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #412 (line in Coconut source)
        __match_args__ = ('getNonNegative',)  #412 (line in Coconut source)
        def __new__(cls, getNonNegative: '_coconut_typevar_A_1'):  #412 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #412 (line in Coconut source)
        @_coconut.property  #412 (line in Coconut source)
        def getNonNegative(self) -> '_coconut_typevar_A_1':  #412 (line in Coconut source)
            raise _coconut.NotImplementedError()  #412 (line in Coconut source)
else:  #412 (line in Coconut source)
    class _coconut_data_fields_NonNegative(_coconut.typing.NamedTuple("NonNegative", [("getNonNegative", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #412 (line in Coconut source)
        __slots__ = ()  #412 (line in Coconut source)
class NonNegative(_coconut_data_fields_NonNegative[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #412 (line in Coconut source)
    """
    newtype NonNegative a = NonNegative {getNonNegative :: a}
    """  #415 (line in Coconut source)

    __slots__ = ()  #412 (line in Coconut source)
    _coconut_is_data = True  #412 (line in Coconut source)
    __match_args__ = ('getNonNegative',)  #412 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #412 (line in Coconut source)
    def __eq__(self, other):  #412 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #412 (line in Coconut source)
    def __hash__(self):  #412 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #412 (line in Coconut source)
    if not TYPE_CHECKING:  #412 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #412 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #412 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #412 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #412 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonNegative,) = _coconut.data_field_getters(1)  #412 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #412 (line in Coconut source)

    @classmethod  #417 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #418 (line in Coconut source)
        return (fmap)(_coconut_base_compose(abs, (NonNegative, 0, False)), arbitrary(tp))  #419 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonNegative]:  #421 (line in Coconut source)
        return (NonNegative(y) for y in shrink(tp, self.getNonNegative) if y >= 0)  #422 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #425 (line in Coconut source)
if TYPE_CHECKING:  #425 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #425 (line in Coconut source)
        __match_args__ = ('getNonZero',)  #425 (line in Coconut source)
        def __new__(cls, getNonZero: '_coconut_typevar_A_2'):  #425 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #425 (line in Coconut source)
        @_coconut.property  #425 (line in Coconut source)
        def getNonZero(self) -> '_coconut_typevar_A_2':  #425 (line in Coconut source)
            raise _coconut.NotImplementedError()  #425 (line in Coconut source)
else:  #425 (line in Coconut source)
    class _coconut_data_fields_NonZero(_coconut.typing.NamedTuple("NonZero", [("getNonZero", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #425 (line in Coconut source)
        __slots__ = ()  #425 (line in Coconut source)
class NonZero(_coconut_data_fields_NonZero[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #425 (line in Coconut source)
    """
    newtype NonZero a = NonZero {getNonZero :: a}
    """  #428 (line in Coconut source)

    __slots__ = ()  #425 (line in Coconut source)
    _coconut_is_data = True  #425 (line in Coconut source)
    __match_args__ = ('getNonZero',)  #425 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #425 (line in Coconut source)
    def __eq__(self, other):  #425 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #425 (line in Coconut source)
    def __hash__(self):  #425 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #425 (line in Coconut source)
    if not TYPE_CHECKING:  #425 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #425 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #425 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #425 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #425 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonZero,) = _coconut.data_field_getters(1)  #425 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #425 (line in Coconut source)

    @classmethod  #430 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #431 (line in Coconut source)
        return (fmap)(NonZero, suchThat(arbitrary(tp), (_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #432 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonZero]:  #434 (line in Coconut source)
        return (NonZero(y) for y in shrink(tp, self.getNonZero) if y != 0)  #435 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #438 (line in Coconut source)
if TYPE_CHECKING:  #438 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.Tuple['T.List[_coconut_typevar_A_3]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #438 (line in Coconut source)
        __match_args__ = ('getNonEmpty',)  #438 (line in Coconut source)
        def __new__(cls, getNonEmpty: 'T.List[_coconut_typevar_A_3]'):  #438 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #438 (line in Coconut source)
        @_coconut.property  #438 (line in Coconut source)
        def getNonEmpty(self) -> 'T.List[_coconut_typevar_A_3]':  #438 (line in Coconut source)
            raise _coconut.NotImplementedError()  #438 (line in Coconut source)
else:  #438 (line in Coconut source)
    class _coconut_data_fields_NonEmptyList(_coconut.typing.NamedTuple("NonEmptyList", [("getNonEmpty", 'T.List[_coconut_typevar_A_3]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #438 (line in Coconut source)
        __slots__ = ()  #438 (line in Coconut source)
class NonEmptyList(_coconut_data_fields_NonEmptyList[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #438 (line in Coconut source)
    """
    newtype NonEmptyList a = NonEmpty {getNonEmpty :: [a]}
    -- arbitrary(NonEmptyList[int]) generates non-empty lists of ints
    """  #442 (line in Coconut source)

    __slots__ = ()  #438 (line in Coconut source)
    _coconut_is_data = True  #438 (line in Coconut source)
    __match_args__ = ('getNonEmpty',)  #438 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #438 (line in Coconut source)
    def __eq__(self, other):  #438 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #438 (line in Coconut source)
    def __hash__(self):  #438 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #438 (line in Coconut source)
    if not TYPE_CHECKING:  #438 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #438 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #438 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #438 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #438 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getNonEmpty,) = _coconut.data_field_getters(1)  #438 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #438 (line in Coconut source)

    @classmethod  #444 (line in Coconut source)
    def __arbitrary__(cls, tp: T.Any=int) -> Gen:  #445 (line in Coconut source)
        return (fmap)(NonEmptyList, listOf1(arbitrary(tp)))  #446 (line in Coconut source)


    def __shrink__(self, tp: T.Any=int) -> _coconut.typing.Iterable[NonEmptyList]:  #448 (line in Coconut source)
        return (NonEmptyList(ys) for ys in shrinkList(_coconut_partial(shrink, tp), self.getNonEmpty) if ys)  #449 (line in Coconut source)


# Properties:



class _Outcome(_coconut.typing.NamedTuple("_Outcome", [("ok", '_coconut.typing.Optional[bool]'), ("args", 'T.Tuple[str, ...]'), ("labels", 'T.Tuple[str, ...]'), ("messages", 'T.Tuple[str, ...]'), ("error", '_coconut.typing.Optional[BaseException]')])):  #455 (line in Coconut source)
    __slots__ = ()  #455 (line in Coconut source)
    _coconut_is_data = True  #455 (line in Coconut source)
    __match_args__ = ('ok', 'args', 'labels', 'messages', 'error')  #455 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #455 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #455 (line in Coconut source)
    def __eq__(self, other):  #455 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #455 (line in Coconut source)
    def __hash__(self):  #455 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #455 (line in Coconut source)
    if not TYPE_CHECKING:  #455 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #455 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #455 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #455 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #455 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ok, args, labels, messages, error,) = _coconut.data_field_getters(5)  #455 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #455 (line in Coconut source)
    def __new__(cls, ok: _coconut.typing.Optional[bool], args: T.Tuple[str, ...]=(), labels: T.Tuple[str, ...]=(), messages: T.Tuple[str, ...]=(), error: _coconut.typing.Optional[BaseException]=None):  #455 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ok, args, labels, messages, error))  #455 (line in Coconut source)
    if not TYPE_CHECKING:  #455 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #455 (line in Coconut source)



class _Rose(_coconut.typing.NamedTuple("_Rose", [("outcome", '_Outcome'), ("children", '_coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]')])):  #464 (line in Coconut source)
    __slots__ = ()  #464 (line in Coconut source)
    _coconut_is_data = True  #464 (line in Coconut source)
    __match_args__ = ('outcome', 'children')  #464 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #464 (line in Coconut source)
    def __eq__(self, other):  #464 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #464 (line in Coconut source)
    def __hash__(self):  #464 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #464 (line in Coconut source)
    if not TYPE_CHECKING:  #464 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #464 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #464 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #464 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #464 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outcome, children,) = _coconut.data_field_getters(2)  #464 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #464 (line in Coconut source)
    def __new__(cls, outcome: _Outcome, children: _coconut.typing.Callable[[], _coconut.typing.Iterable[T.Any]]=lambda: ()):  #464 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (outcome, children))  #464 (line in Coconut source)
    if not TYPE_CHECKING:  #464 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #464 (line in Coconut source)



class Property(_coconut.typing.NamedTuple("Property", [("rose", '_coconut.typing.Callable[[int, _random.Random], _Rose]'), ("max_success", '_coconut.typing.Optional[int]')])):  #467 (line in Coconut source)
    """
    data Property
    -- a testable property; build one with property, forAll, (==>), ...
    """  #471 (line in Coconut source)
    __slots__ = ()  #467 (line in Coconut source)
    _coconut_is_data = True  #467 (line in Coconut source)
    __match_args__ = ('rose', 'max_success')  #467 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #467 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #467 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #467 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #467 (line in Coconut source)
    def __eq__(self, other):  #467 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #467 (line in Coconut source)
    def __hash__(self):  #467 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #467 (line in Coconut source)
    if not TYPE_CHECKING:  #467 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #467 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #467 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #467 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rose, max_success,) = _coconut.data_field_getters(2)  #467 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #467 (line in Coconut source)
    def __new__(cls, rose: _coconut.typing.Callable[[int, _random.Random], _Rose], max_success: _coconut.typing.Optional[int]=None):  #467 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rose, max_success))  #467 (line in Coconut source)
    if not TYPE_CHECKING:  #467 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #467 (line in Coconut source)

    def __repr__(self) -> str:  #472 (line in Coconut source)
        return "<Property>"  #472 (line in Coconut source)



@_coconut_tco  #475 (line in Coconut source)
def _bool_rose(ok: _coconut.typing.Optional[bool]) -> _Rose:  #475 (line in Coconut source)
    return _coconut_tail_call_of(_Rose)(_Outcome(ok))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool_rose)  #475 (line in Coconut source)


@_coconut_tco  #479 (line in Coconut source)
def _call_rose(func: _coconut.typing.Callable[[], T.Any], n: int, r: _random.Random) -> _Rose:  #479 (line in Coconut source)
    try:  #480 (line in Coconut source)
        result = func()  #481 (line in Coconut source)
    except Exception as err:  #482 (line in Coconut source)
        return _coconut_tail_call_of(_Rose)(_Outcome(False, error=err))  #483 (line in Coconut source)
    return _coconut_tail_call_of(property(result).rose)(n, r)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_rose)  #479 (line in Coconut source)


def _param_types(func: _coconut.typing.Callable[..., T.Any]) -> T.List[T.Any]:  #487 (line in Coconut source)
    import inspect  #488 (line in Coconut source)
    hints = T.get_type_hints(func)  #489 (line in Coconut source)
    return [hints.get(p.name, T.Any) for p in inspect.signature(func).parameters.values() if p.default is inspect.Parameter.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param_types)  #487 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def _function_property(func: _coconut.typing.Callable[..., T.Any], types: _coconut.typing.Sequence[T.Any], args: T.Tuple[T.Any, ...]=()) -> Property:  #497 (line in Coconut source)
    if not types:  #500 (line in Coconut source)
        return _coconut_tail_call_of(Property)(lambda n, r: _call_rose(lambda: func(*args), n, r))  #500 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(arbitrary(types[0]), _coconut_partial(shrink, types[0]), lambda x: _function_property(func, types[1:], args + (x,)))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_property)  #497 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def property(prop: T.Any) -> Property:  #507 (line in Coconut source)
    """
    property :: Testable prop => prop -> Property
    -- a Property from a bool, a Property, None (success), or a function
    --  whose parameters are annotated with the types to generate; a
    --  function that raises (e.g. on a failed assert) fails
    """  #513 (line in Coconut source)
    _coconut_case_match_to_0 = prop  #514 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #515 (line in Coconut source)
    if TYPE_CHECKING:  #515 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #515 (line in Coconut source)
    _coconut_match_temp_73 = Property  #515 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_73)):  #515 (line in Coconut source)
        _coconut_match_temp_74 = _coconut.getattr(_coconut_match_temp_73, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_73)  #515 (line in Coconut source)
        _coconut_case_match_check_0 = True  #515 (line in Coconut source)
    if _coconut_case_match_check_0:  #515 (line in Coconut source)
        _coconut_case_match_check_0 = False  #515 (line in Coconut source)
        if not _coconut_case_match_check_0:  #515 (line in Coconut source)
            if _coconut_match_temp_74:  #515 (line in Coconut source)
                if TYPE_CHECKING:  #515 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_0, Property)  #515 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_case_match_to_0  #515 (line in Coconut source)
                else:  #515 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #515 (line in Coconut source)
                _coconut_case_match_check_0 = True  #515 (line in Coconut source)

        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #515 (line in Coconut source)
            if not _coconut_match_temp_74:  #515 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_self_match(Property, _coconut_case_match_to_0)  #515 (line in Coconut source)
                _coconut_match_temp_77 = _coconut.getattr(Property, '__match_args__', ())  #515 (line in Coconut source)
                _coconut_match_temp_78 = _coconut.tuple(_coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_77[i]) for i in _coconut.range(0, _coconut.len(_coconut_match_temp_77)))  #515 (line in Coconut source)
                _coconut_case_match_check_0 = True  #515 (line in Coconut source)
            if _coconut_case_match_check_0:  #515 (line in Coconut source)
                _coconut_case_match_check_0 = False  #515 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #515 (line in Coconut source)
                    if _coconut_match_temp_76:  #515 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #515 (line in Coconut source)

                if not _coconut_case_match_check_0:  #515 (line in Coconut source)
                    if not _coconut_match_temp_76:  #515 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut.getattr(Property, '__match_args__', ())  # type: _coconut.typing.Any  #515 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_79) is not _coconut.tuple:  #515 (line in Coconut source)
                            raise _coconut.TypeError("Property.__match_args__ must be a tuple")  #515 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_79) < 0:  #515 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Property' only supports %s)" % (_coconut.len(_coconut_match_temp_79),))  #515 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #515 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #515 (line in Coconut source)
        return prop  #516 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #517 (line in Coconut source)
        if TYPE_CHECKING:  #517 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #517 (line in Coconut source)
            _coconut_match_temp_80 = False  # type: _coconut.bool  #517 (line in Coconut source)
        _coconut_case_match_check_0 = True  #517 (line in Coconut source)
        if _coconut_case_match_check_0:  #517 (line in Coconut source)
            _coconut_case_match_check_0 = False  #517 (line in Coconut source)
            if not _coconut_case_match_check_0:  #517 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, bool):  #517 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_self_match(bool, _coconut_case_match_to_0)  #517 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #517 (line in Coconut source)
                if _coconut_case_match_check_0:  #517 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #517 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #517 (line in Coconut source)
                        if _coconut_match_temp_80:  #517 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #517 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #517 (line in Coconut source)
                        if not _coconut_match_temp_80:  #517 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #517 (line in Coconut source)



            if not _coconut_case_match_check_0:  #517 (line in Coconut source)
                if _coconut_case_match_to_0 is None:  #517 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #517 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #517 (line in Coconut source)
            return _coconut_tail_call_of(Property)(const(_bool_rose(prop is not False)))  #518 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #519 (line in Coconut source)
        if TYPE_CHECKING:  #519 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #519 (line in Coconut source)
        _coconut_case_match_check_0 = True  #519 (line in Coconut source)
        if _coconut_case_match_check_0 and not (callable(prop)):  #519 (line in Coconut source)
            _coconut_case_match_check_0 = False  #519 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #519 (line in Coconut source)
            if TYPE_CHECKING:  #519 (line in Coconut source)
                assert callable(prop)  #519 (line in Coconut source)
            return _coconut_tail_call_of(_function_property)(prop, _param_types(prop))  #520 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #514 (line in Coconut source)
        if TYPE_CHECKING:  #514 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #514 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Property):  #514 (line in Coconut source)
                _coconut.match_already_handled()  #514 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, bool):  #514 (line in Coconut source)
                _coconut.match_already_handled()  #514 (line in Coconut source)
            elif _coconut_case_match_to_0 is None:  #514 (line in Coconut source)
                _coconut.match_already_handled()  #514 (line in Coconut source)
            else:  #514 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #514 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #514 (line in Coconut source)

    raise TypeError("not a testable property: " + repr(prop))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(property)  #507 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def _with_arg(shown: str, rose: _Rose) -> _Rose:  #524 (line in Coconut source)
    return _coconut_tail_call_of(rose._replace)(outcome=rose.outcome._replace(args=(shown,) + rose.outcome.args))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_arg)  #524 (line in Coconut source)


def _rose_for(shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, seed: int, x: T.Any,) -> _Rose:  #528 (line in Coconut source)
    """The outcome of func(x), whose children try shrinking x first, then func's own arguments."""  #536 (line in Coconut source)
    _coconut_where_tagged_0 = _map_rose(_coconut_partial(_with_arg, show_arg(x)), _call_rose(lambda: func(x), n, _random.Random(seed)))  #538 (line in Coconut source)


    return _coconut_where_tagged_0._replace(children=lambda: _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (_rose_for(shrinker, func, show_arg, n, seed, y) for y in shrinker(x)), lambda: _coconut_where_tagged_0.children()))))  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rose_for)  #528 (line in Coconut source)


def _for_all_rose(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any], show_arg: _coconut.typing.Callable[[T.Any], str], n: int, r: _random.Random) -> _Rose:  #541 (line in Coconut source)
    _coconut_where_x_0 = gen.run(n, r)  #550 (line in Coconut source)


    return _rose_for(shrinker, func, show_arg, n, r.getrandbits(64), _coconut_where_x_0)  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_for_all_rose)  #541 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def forAllShrinkShow(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], show_arg: _coconut.typing.Callable[[T.Any], str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #553 (line in Coconut source)
    """
    forAllShrinkShow :: Testable prop => Gen a -> (a -> [a]) -> (a -> String) -> (a -> prop) -> Property
    """  #561 (line in Coconut source)
    return _coconut_tail_call_of(Property)(_coconut_partial(_for_all_rose, gen, shrinker, func, show_arg))  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrinkShow)  #553 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def forAllShrink(gen: Gen, shrinker: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #565 (line in Coconut source)
    """
    forAllShrink :: (Show a, Testable prop) => Gen a -> (a -> [a]) -> (a -> prop) -> Property
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrinkShow)(gen, shrinker, show, func)  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAllShrink)  #565 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def forAll(gen: Gen, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Property:  #574 (line in Coconut source)
    """
    forAll :: (Show a, Testable prop) => Gen a -> (a -> prop) -> Property
    -- checks func on values from gen (which aren't shrunk)
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(forAllShrink)(gen, const(()), func)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forAll)  #574 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def _map_rose(func: _coconut.typing.Callable[[_Rose], _Rose], rose: _Rose) -> _Rose:  #582 (line in Coconut source)
    return _coconut_tail_call_of(func(rose)._replace)(children=lambda: (_map_rose(func, c) for c in rose.children()))  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_rose)  #582 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def _map_property(func: _coconut.typing.Callable[[_Rose], _Rose], prop: T.Any) -> Property:  #586 (line in Coconut source)
    return _coconut_tail_call_of(((lambda p: p._replace(rose=lambda n, r: _map_rose(func, p.rose(n, r))))))(property(prop))  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_property)  #586 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def implies(cond: bool, prop: T.Any) -> Property:  #590 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- discards the test case unless cond
    """  #594 (line in Coconut source)
    if cond:  #595 (line in Coconut source)
        return _coconut_tail_call_of(property)(prop)  #595 (line in Coconut source)
    return _coconut_tail_call_of(Property)(const(_bool_rose(None)))  #595 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(implies)  #590 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def _coconut_op_U3d_U3d_U3e(cond: bool, prop) -> Property:  #601 (line in Coconut source)
    """
    (==>) :: Testable prop => Bool -> prop -> Property
    -- (x > 0) ==> (y == 1); the parentheses are needed
    """  #605 (line in Coconut source)
    return _coconut_tail_call_of(implies)(cond, prop)  #606 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3e)  #601 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x, y) -> Property:  #612 (line in Coconut source)
    """
    (===) :: (Eq a, Show a) => a -> a -> Property
    -- x == y, showing both sides when it fails
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(counterexample)(show(x) + (" == " if x == y else " /= ") + show(y), x == y)  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #612 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def counterexample(msg: str, prop: T.Any) -> Property:  #620 (line in Coconut source)
    """
    counterexample :: Testable prop => String -> prop -> Property
    -- prints msg when the property fails
    """  #624 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=rose.outcome._replace(messages=rose.outcome.messages + (msg,))), prop)  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterexample)  #620 (line in Coconut source)


@_coconut_tco  #628 (line in Coconut source)
def label(name: str, prop: T.Any) -> Property:  #628 (line in Coconut source)
    """
    label :: Testable prop => String -> prop -> Property
    -- reports the distribution of labels among the passing tests
    """  #632 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(lambda rose: rose._replace(outcome=rose.outcome._replace(labels=rose.outcome.labels + (name,))), prop)  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #628 (line in Coconut source)


@_coconut_tco  #636 (line in Coconut source)
def collect(x: T.Any, prop: T.Any) -> Property:  #636 (line in Coconut source)
    """
    collect :: (Show a, Testable prop) => a -> prop -> Property
    """  #639 (line in Coconut source)
    return _coconut_tail_call_of(label)(show(x), prop)  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #636 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def classify(cond: bool, name: str, prop: T.Any) -> Property:  #643 (line in Coconut source)
    """
    classify :: Testable prop => Bool -> String -> prop -> Property
    """  #646 (line in Coconut source)
    if cond:  #647 (line in Coconut source)
        return _coconut_tail_call_of(label)(name, prop)  #647 (line in Coconut source)
    return _coconut_tail_call_of(property)(prop)  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classify)  #643 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def noShrinking(prop: T.Any) -> Property:  #650 (line in Coconut source)
    """
    noShrinking :: Testable prop => prop -> Property
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of(_map_property)(_coconut.operator.methodcaller("_replace", children=lambda: ()), prop)  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noShrinking)  #650 (line in Coconut source)


@_coconut_tco  #657 (line in Coconut source)
def withMaxSuccess(n: int, prop: T.Any) -> Property:  #657 (line in Coconut source)
    """
    withMaxSuccess :: Testable prop => Int -> prop -> Property
    """  #660 (line in Coconut source)
    return _coconut_tail_call_of(property(prop)._replace)(max_success=n)  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMaxSuccess)  #657 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def once(prop: T.Any) -> Property:  #664 (line in Coconut source)
    """
    once :: Testable prop => prop -> Property
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(withMaxSuccess)(1, prop)  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #664 (line in Coconut source)


def _conjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #671 (line in Coconut source)
    _coconut_where_roses_0 = [p.rose(n, r) for p in props]  #676 (line in Coconut source)


    return (_Rose(_Outcome(None if any((rose.outcome.ok is None for rose in _coconut_where_roses_0)) else True, labels=tuple((lab for rose in _coconut_where_roses_0 for lab in rose.outcome.labels)))) if (__coconut_none_coalesce_0__ := next((rose for rose in _coconut_where_roses_0 if rose.outcome.ok is False), None)) is None else __coconut_none_coalesce_0__)  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjoin_rose)  #671 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def conjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #679 (line in Coconut source)
    """
    conjoin :: Testable prop => [prop] -> Property
    -- holds if every property holds
    """  #683 (line in Coconut source)
    return _coconut_tail_call_of(Property)(_coconut_partial(_conjoin_rose, [property(p) for p in props]))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjoin)  #679 (line in Coconut source)


def _disjoin_rose(props: _coconut.typing.Sequence[Property], n: int, r: _random.Random) -> _Rose:  #687 (line in Coconut source)
    _coconut_where_roses_1 = [p.rose(n, r) for p in props]  #689 (line in Coconut source)


    return (_Rose(_Outcome(False, messages=tuple((m for rose in _coconut_where_roses_1 for m in rose.outcome.messages)))) if (__coconut_none_coalesce_1__ := next((rose for rose in _coconut_where_roses_1 if rose.outcome.ok), None)) is None else __coconut_none_coalesce_1__)  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disjoin_rose)  #687 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def disjoin(props: _coconut.typing.Iterable[T.Any]) -> Property:  #692 (line in Coconut source)
    """
    disjoin :: Testable prop => [prop] -> Property
    -- holds if any property holds
    """  #696 (line in Coconut source)
    return _coconut_tail_call_of(Property)(_coconut_partial(_disjoin_rose, [property(p) for p in props]))  #697 (line in Coconut source)


# Running properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoin)  #692 (line in Coconut source)


class Args(_coconut.typing.NamedTuple("Args", [("maxSuccess", 'int'), ("maxDiscardRatio", 'int'), ("maxSize", 'int'), ("maxShrinks", 'int'), ("chatty", 'bool'), ("seed", '_coconut.typing.Optional[int]')])):  #703 (line in Coconut source)
    """
    data Args = Args {maxSuccess, maxDiscardRatio, maxSize, maxShrinks :: Int, chatty :: Bool, ...}
    -- change stdArgs with _replace, as in stdArgs._replace(maxSuccess=1000)
    """  #714 (line in Coconut source)


    __slots__ = ()  #703 (line in Coconut source)
    _coconut_is_data = True  #703 (line in Coconut source)
    __match_args__ = ('maxSuccess', 'maxDiscardRatio', 'maxSize', 'maxShrinks', 'chatty', 'seed')  #703 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #703 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #703 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #703 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #703 (line in Coconut source)
    def __eq__(self, other):  #703 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #703 (line in Coconut source)
    def __hash__(self):  #703 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #703 (line in Coconut source)
    if not TYPE_CHECKING:  #703 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #703 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #703 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #703 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #703 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed,) = _coconut.data_field_getters(6)  #703 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #703 (line in Coconut source)
    def __new__(cls, maxSuccess: int=100, maxDiscardRatio: int=10, maxSize: int=100, maxShrinks: int=1000, chatty: bool=True, seed: _coconut.typing.Optional[int]=None):  #703 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (maxSuccess, maxDiscardRatio, maxSize, maxShrinks, chatty, seed))  #703 (line in Coconut source)
    if not TYPE_CHECKING:  #703 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #703 (line in Coconut source)

stdArgs = Args()  #717 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #720 (line in Coconut source)
    """
    data Result = Success {...} | GaveUp {...} | Failure {...}
    """  #723 (line in Coconut source)
    __slots__ = ()  #720 (line in Coconut source)
    if TYPE_CHECKING:  #720 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[GaveUp], _coconut.typing.Type[Failure]], ...]]'  #720 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #720 (line in Coconut source)
    else:  #720 (line in Coconut source)
        _coconut_union_variants = ('Success', 'GaveUp', 'Failure')  #720 (line in Coconut source)
_coconut_union_Result.__name__ = _coconut_union_Result.__qualname__ = _coconut_py_str('Result')  #720 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("numTests", 'int'), ("labels", 'T.Dict[str, int]'), ("output", 'str')]), _coconut.union_variant):  #724 (line in Coconut source)
    __slots__ = ()  #724 (line in Coconut source)
    _coconut_is_data = True  #724 (line in Coconut source)
    __match_args__ = ('numTests', 'labels', 'output')  #724 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #724 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #724 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #724 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #724 (line in Coconut source)
    def __eq__(self, other):  #724 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #724 (line in Coconut source)
    def __hash__(self):  #724 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #724 (line in Coconut source)
    if not TYPE_CHECKING:  #724 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #724 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #724 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #724 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #724 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, labels, output,) = _coconut.data_field_getters(3)  #724 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #724 (line in Coconut source)

class GaveUp(_coconut_union_Result, _coconut.typing.NamedTuple("GaveUp", [("numTests", 'int'), ("numDiscarded", 'int'), ("output", 'str')]), _coconut.union_variant):  #725 (line in Coconut source)
    __slots__ = ()  #725 (line in Coconut source)
    _coconut_is_data = True  #725 (line in Coconut source)
    __match_args__ = ('numTests', 'numDiscarded', 'output')  #725 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #725 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #725 (line in Coconut source)
    def __eq__(self, other):  #725 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #725 (line in Coconut source)
    def __hash__(self):  #725 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #725 (line in Coconut source)
    if not TYPE_CHECKING:  #725 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #725 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #725 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #725 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #725 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numDiscarded, output,) = _coconut.data_field_getters(3)  #725 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #725 (line in Coconut source)

class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("numTests", 'int'), ("numShrinks", 'int'), ("failingTestCase", 'T.List[str]'), ("reason", 'str'), ("theException", '_coconut.typing.Optional[BaseException]'), ("output", 'str')]), _coconut.union_variant):  #726 (line in Coconut source)
    __slots__ = ()  #726 (line in Coconut source)
    _coconut_is_data = True  #726 (line in Coconut source)
    __match_args__ = ('numTests', 'numShrinks', 'failingTestCase', 'reason', 'theException', 'output')  #726 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #726 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #726 (line in Coconut source)
    def __eq__(self, other):  #726 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #726 (line in Coconut source)
    def __hash__(self):  #726 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #726 (line in Coconut source)
    if not TYPE_CHECKING:  #726 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #726 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #726 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #726 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #726 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numTests, numShrinks, failingTestCase, reason, theException, output,) = _coconut.data_field_getters(6)  #726 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #726 (line in Coconut source)



if TYPE_CHECKING:  #720 (line in Coconut source)
    Result = Success | GaveUp | Failure  #720 (line in Coconut source)
else:  #720 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, GaveUp, Failure)  #720 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #720 (line in Coconut source)
    Result = _coconut_union_Result  #720 (line in Coconut source)

def isSuccess(result: Result) -> bool:  #736 (line in Coconut source)
    """
    isSuccess :: Result -> Bool
    """  #739 (line in Coconut source)
    return (isinstance)(result, Success)  #740 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuccess)  #736 (line in Coconut source)


def _first_failing_child(rose: T.Any) -> T.Any:  #743 (line in Coconut source)
    return next((c for c in rose.children() if c.outcome.ok is False), None)  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_failing_child)  #743 (line in Coconut source)


def _shrink_failure(rose: _Rose, max_shrinks: int) -> (_coconut.typing.Tuple[_Rose, int]):  #747 (line in Coconut source)
    _coconut_where_steps_0 = (list)(_coconut_iter_getitem(((takewhile)(lambda x: x is not None, iterate(_first_failing_child, rose))), _coconut.slice(None, max_shrinks + 1)))  #749 (line in Coconut source)


    return (_coconut_where_steps_0[-1], len(_coconut_where_steps_0) - 1)  #748 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_failure)  #747 (line in Coconut source)


def _plural(n: int, word: str) -> str:  #752 (line in Coconut source)
    return str(n) + " " + word + ("" if n == 1 else "s")  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #752 (line in Coconut source)


def _label_lines(labels: T.Mapping[str, int], passed: int) -> str:  #756 (line in Coconut source)
    return "".join(("\n" + str(round(100 * k / passed)) + "% " + name for name, k in sorted(labels.items(), key=lambda item: (-item[1], item[0]))))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label_lines)  #756 (line in Coconut source)


def _failure(tests: int, rose: _Rose, args: Args) -> Result:  #763 (line in Coconut source)
    _coconut_where_final_0, _coconut_where_shrinks_0 = _shrink_failure(rose, args.maxShrinks)  #765 (line in Coconut source)
    _coconut_where_failed_0 = _coconut_where_final_0.outcome  #766 (line in Coconut source)
    _coconut_where_reason_0 = "Falsified" if _coconut_where_failed_0.error is None else "Exception thrown: " + repr(_coconut_where_failed_0.error)  #767 (line in Coconut source)
    _coconut_where_output_0 = ("*** Failed! " + _coconut_where_reason_0 + " (after " + _plural(tests, "test") + (" and " + _plural(_coconut_where_shrinks_0, "shrink") if _coconut_where_shrinks_0 else "") + "):" + "".join(("\n" + line for line in _coconut_where_failed_0.args + _coconut_where_failed_0.messages)))  #768 (line in Coconut source)


    return Failure(tests, _coconut_where_shrinks_0, list(_coconut_where_failed_0.args), _coconut_where_reason_0, _coconut_where_failed_0.error, _coconut_where_output_0)  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #763 (line in Coconut source)


class _Run(_coconut.typing.NamedTuple("_Run", [("passed", 'int'), ("discarded", 'int'), ("labels", 'T.Dict[str, int]'), ("result", '_coconut.typing.Optional[Result]')])):  #775 (line in Coconut source)
    __slots__ = ()  #775 (line in Coconut source)
    _coconut_is_data = True  #775 (line in Coconut source)
    __match_args__ = ('passed', 'discarded', 'labels', 'result')  #775 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #775 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #775 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #775 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #775 (line in Coconut source)
    def __eq__(self, other):  #775 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #775 (line in Coconut source)
    def __hash__(self):  #775 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #775 (line in Coconut source)
    if not TYPE_CHECKING:  #775 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #775 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #775 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #775 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #775 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, discarded, labels, result,) = _coconut.data_field_getters(4)  #775 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #775 (line in Coconut source)
    def __new__(cls, passed: int=0, discarded: int=0, labels: T.Dict[str, int]={}, result: _coconut.typing.Optional[Result]=None):  #775 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, discarded, labels, result))  #775 (line in Coconut source)
    if not TYPE_CHECKING:  #775 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #775 (line in Coconut source)



if TYPE_CHECKING:  #778 (line in Coconut source)
    @_coconut_tco  #778 (line in Coconut source)
    def _test_once(args: Args, p: Property, max_success: int, rng: _random.Random, run: _Run) -> _Run:  #778 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #778 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #778 (line in Coconut source)
else:  #778 (line in Coconut source)
    @_coconut_tco  #778 (line in Coconut source)
    @_coconut_mark_as_match  #779 (line in Coconut source)
    def _test_once(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #778 (line in Coconut source)
        """Run one more test case, returning the new state of the run."""  #778 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #778 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #778 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #778 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #778 (line in Coconut source)
        if TYPE_CHECKING:  #778 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #778 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #778 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #778 (line in Coconut source)
        if not _coconut_match_check_2:  #781 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #781 (line in Coconut source)
            _coconut_match_set_name_max_success = _coconut_sentinel  #781 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #781 (line in Coconut source)
            if TYPE_CHECKING:  #781 (line in Coconut source)
                max_success = _coconut_sentinel  #781 (line in Coconut source)
                run = _coconut_sentinel  #781 (line in Coconut source)
            if (4 <= _coconut_match_args_len <= 5) and ("max_success" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("run" in _coconut_match_kwargs)):  #781 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("max_success")  #781 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("run")  #781 (line in Coconut source)
                _coconut_match_set_name_max_success = _coconut_match_temp_81  #781 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_82  #781 (line in Coconut source)
                if not _coconut_match_kwargs:  #781 (line in Coconut source)
                    _coconut_match_check_2 = True  #781 (line in Coconut source)
            if _coconut_match_check_2:  #781 (line in Coconut source)
                if _coconut_match_set_name_max_success is not _coconut_sentinel:  #781 (line in Coconut source)
                    max_success = _coconut_match_set_name_max_success  #781 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #781 (line in Coconut source)
                    run = _coconut_match_set_name_run  #781 (line in Coconut source)
            if _coconut_match_check_2 and not (run.passed >= max_success):  #781 (line in Coconut source)
                _coconut_match_check_2 = False  #781 (line in Coconut source)

            if _coconut_match_check_2:  #781 (line in Coconut source)

                    if TYPE_CHECKING:  #781 (line in Coconut source)
                        assert run.passed >= max_success  #781 (line in Coconut source)
                    return _coconut_tail_call_of(run._replace)(result=Success(run.passed, dict(run.labels), "+++ OK, passed " + _plural(run.passed, "test") + ("." if not run.labels else ":" + _label_lines(run.labels, run.passed))))  #781 (line in Coconut source)

        if not _coconut_match_check_2:  #790 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #790 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #790 (line in Coconut source)
            _coconut_match_set_name_max_success = _coconut_sentinel  #790 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #790 (line in Coconut source)
            if TYPE_CHECKING:  #790 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #790 (line in Coconut source)
                args = _coconut_sentinel  #790 (line in Coconut source)
                max_success = _coconut_sentinel  #790 (line in Coconut source)
                run = _coconut_sentinel  #790 (line in Coconut source)
            if (4 <= _coconut_match_args_len <= 5) and ("args" not in _coconut_match_kwargs) and ("max_success" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("run" in _coconut_match_kwargs)):  #790 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("args")  #790 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("max_success")  #790 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("run")  #790 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_83  #790 (line in Coconut source)
                _coconut_match_set_name_max_success = _coconut_match_temp_84  #790 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_85  #790 (line in Coconut source)
                if not _coconut_match_kwargs:  #790 (line in Coconut source)
                    _coconut_match_check_2 = True  #790 (line in Coconut source)
            if _coconut_match_check_2:  #790 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #790 (line in Coconut source)
                    args = _coconut_match_set_name_args  #790 (line in Coconut source)
                if _coconut_match_set_name_max_success is not _coconut_sentinel:  #790 (line in Coconut source)
                    max_success = _coconut_match_set_name_max_success  #790 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #790 (line in Coconut source)
                    run = _coconut_match_set_name_run  #790 (line in Coconut source)
            if _coconut_match_check_2 and not (run.discarded >= args.maxDiscardRatio * max_success):  #790 (line in Coconut source)
                _coconut_match_check_2 = False  #790 (line in Coconut source)

            if _coconut_match_check_2:  #790 (line in Coconut source)

                    if TYPE_CHECKING:  #790 (line in Coconut source)
                        assert run.discarded >= args.maxDiscardRatio * max_success  #790 (line in Coconut source)
                    return _coconut_tail_call_of(run._replace)(result=GaveUp(run.passed, run.discarded, "*** Gave up! Passed only " + _plural(run.passed, "test") + "; " + str(run.discarded) + " discarded tests."))  #790 (line in Coconut source)

        if not _coconut_match_check_2:  #799 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #799 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #799 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #799 (line in Coconut source)
            _coconut_match_set_name_max_success = _coconut_sentinel  #799 (line in Coconut source)
            _coconut_match_set_name_rng = _coconut_sentinel  #799 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #799 (line in Coconut source)
            if TYPE_CHECKING:  #799 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #799 (line in Coconut source)
                args = _coconut_sentinel  #799 (line in Coconut source)
                p = _coconut_sentinel  #799 (line in Coconut source)
                max_success = _coconut_sentinel  #799 (line in Coconut source)
                rng = _coconut_sentinel  #799 (line in Coconut source)
                run = _coconut_sentinel  #799 (line in Coconut source)
            if (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("max_success" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("rng" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("run" in _coconut_match_kwargs)):  #799 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("args")  #799 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #799 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("max_success")  #799 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rng")  #799 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("run")  #799 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_86  #799 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_87  #799 (line in Coconut source)
                _coconut_match_set_name_max_success = _coconut_match_temp_88  #799 (line in Coconut source)
                _coconut_match_set_name_rng = _coconut_match_temp_89  #799 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_90  #799 (line in Coconut source)
                if not _coconut_match_kwargs:  #799 (line in Coconut source)
                    _coconut_match_check_2 = True  #799 (line in Coconut source)
            if _coconut_match_check_2:  #799 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #799 (line in Coconut source)
                    args = _coconut_match_set_name_args  #799 (line in Coconut source)
                if _coconut_match_set_name_p is not _coconut_sentinel:  #799 (line in Coconut source)
                    p = _coconut_match_set_name_p  #799 (line in Coconut source)
                if _coconut_match_set_name_max_success is not _coconut_sentinel:  #799 (line in Coconut source)
                    max_success = _coconut_match_set_name_max_success  #799 (line in Coconut source)
                if _coconut_match_set_name_rng is not _coconut_sentinel:  #799 (line in Coconut source)
                    rng = _coconut_match_set_name_rng  #799 (line in Coconut source)
                if _coconut_match_set_name_run is not _coconut_sentinel:  #799 (line in Coconut source)
                    run = _coconut_match_set_name_run  #799 (line in Coconut source)

            if _coconut_match_check_2:  #799 (line in Coconut source)

                    rose = p.rose(min(args.maxSize, (run.passed * args.maxSize) // max_success + run.discarded // 10), rng)  #800 (line in Coconut source)
                    _coconut_case_match_to_1 = rose.outcome.ok  #801 (line in Coconut source)
                    _coconut_case_match_check_1 = False  # type: _coconut.bool  #802 (line in Coconut source)
                    if TYPE_CHECKING:  #802 (line in Coconut source)
                        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #802 (line in Coconut source)
                    if _coconut_case_match_to_1 is None:  #802 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #802 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #802 (line in Coconut source)
                        return _coconut_tail_call_of(run._replace)(discarded=run.discarded + 1)  #802 (line in Coconut source)
                    if _coconut_case_match_check_1 is False:  #803 (line in Coconut source)
                        if TYPE_CHECKING:  #803 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #803 (line in Coconut source)
                        if _coconut_case_match_to_1 is True:  #803 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #803 (line in Coconut source)
                        if _coconut_case_match_check_1 is True:  #803 (line in Coconut source)
                            return _coconut_tail_call_of(run._replace)(passed=run.passed + 1, labels=reduce(lambda labels, name: labels | {name: labels.get(name, 0) + 1}, rose.outcome.labels, run.labels))  #803 (line in Coconut source)
                    return _coconut_tail_call_of(run._replace)(result=_failure(run.passed + 1, rose, args))  #807 (line in Coconut source)



        if _coconut_match_check_2 is False:  #778 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test_once:', _coconut_match_args)  #778 (line in Coconut source)




def _check(args: Args, prop: T.Any) -> Result:  #810 (line in Coconut source)
    _coconut_where_p_0 = property(prop)  #812 (line in Coconut source)


    return (T.cast)(Result, (_coconut_iter_getitem(((dropwhile)(lambda run: run.result is None, iterate(_coconut_partial(_test_once, args, _coconut_where_p_0, (args.maxSuccess if (__coconut_none_coalesce_2__ := _coconut_where_p_0.max_success) is None else __coconut_none_coalesce_2__), _random.Random(args.seed)), _Run()))), (0))).result)  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #810 (line in Coconut source)


def _report(args: Args, result: Result) -> Result:  #815 (line in Coconut source)
    return ident(result, side_effect=lambda _: _builtins.print(result.output) if args.chatty else None)  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report)  #815 (line in Coconut source)


@_coconut_tco  #819 (line in Coconut source)
def quickCheckWithResult(args: Args, prop: T.Any) -> IO:  #819 (line in Coconut source)
    """
    quickCheckWithResult :: Testable prop => Args -> prop -> IO Result
    """  #822 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _report(args, _check(args, prop)))  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWithResult)  #819 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def quickCheckResult(prop: T.Any) -> IO:  #826 (line in Coconut source)
    """
    quickCheckResult :: Testable prop => prop -> IO Result
    """  #829 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWithResult)(stdArgs, prop)  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckResult)  #826 (line in Coconut source)


def quickCheckWith(args: Args, prop: T.Any) -> IO:  #833 (line in Coconut source)
    """
    quickCheckWith :: Testable prop => Args -> prop -> IO ()
    """  #836 (line in Coconut source)
    return (fmap)(const(()), quickCheckWithResult(args, prop))  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheckWith)  #833 (line in Coconut source)


@_coconut_tco  #840 (line in Coconut source)
def quickCheck(prop: T.Any) -> IO:  #840 (line in Coconut source)
    """
    quickCheck :: Testable prop => prop -> IO ()
    -- checks prop on 100 random test cases, printing the outcome (and a
    --  shrunk counterexample if it fails)
    """  #845 (line in Coconut source)
    return _coconut_tail_call_of(quickCheckWith)(stdArgs, prop)  #846 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quickCheck)  #840 (line in Coconut source)


def _assert_property(args: Args, prop: T.Any) -> T.Tuple[()]:  #849 (line in Coconut source)
    result = _check(args, prop)  #850 (line in Coconut source)
    if not isSuccess(result):  #851 (line in Coconut source)
        raise AssertionError(result.output)  #852 (line in Coconut source)
    return ()  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_assert_property)  #849 (line in Coconut source)


@_coconut_tco  #856 (line in Coconut source)
def assertProperty(prop: T.Any, args: Args=stdArgs._replace(chatty=False)) -> T.Tuple[()]:  #856 (line in Coconut source)
    """
    assertProperty :: Testable prop => prop -> ()
    -- runs quickCheck immediately, raising an AssertionError with the
    --  counterexample if it fails (for use in pytest; not in Haskell)
    """  #861 (line in Coconut source)
    return _coconut_tail_call_of(_assert_property)(args, prop)  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertProperty)  #856 (line in Coconut source)


__all__ = ["Gen", "asGen", "choose", "elements", "oneof", "frequency", "sized", "getSize", "resize", "scale", "vectorOf", "listOf", "listOf1", "suchThat", "suchThatMaybe", "sublistOf", "shuffle", "generate", "sample_", "sample", "arbitrary", "vector", "shrinkIntegral", "shrinkList", "shrink", "Positive", "NonNegative", "NonZero", "NonEmptyList", "Property", "property", "forAllShrinkShow", "forAllShrink", "forAll", "implies", "_coconut_op_U3d_U3d_U3e", "_coconut_op_U3d_U3d_U3d", "counterexample", "label", "collect", "classify", "noShrinking", "withMaxSuccess", "once", "conjoin", "disjoin", "Args", "stdArgs", "Result", "Success", "GaveUp", "Failure", "isSuccess", "quickCheckWithResult", "quickCheckResult", "quickCheckWith", "quickCheck", "assertProperty"]  #865 (line in Coconut source)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc396ce3e

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Control/Lens/Traversal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Traversal: optics with any number of foci.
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
from collections.abc import Mapping as _Mapping  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import pure_as  #8 (line in Coconut source)
from prelude.base.classes import ap  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import Polymorphic  #8 (line in Coconut source)
from prelude.base.foldable import traverse as _traverse  #9 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #9 (line in Coconut source)
from prelude.base.foldable import mapAccumR  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import EmptyStructure  #10 (line in Coconut source)
from prelude.Control.Applicative import ZipList  #11 (line in Coconut source)
from prelude.Control.Comonad.Store import Store  #12 (line in Coconut source)
from prelude.Control.Lens.Internal import Indexed  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import applied  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import withIndices  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import together  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import foci_from  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import refill  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import onFoci  #13 (line in Coconut source)
from prelude.Control.Lens.Internal import _contravariant  #13 (line in Coconut source)
from prelude.Control.Lens.Fold import has  #24 (line in Coconut source)
from prelude.Control.Lens.Fold import toListOf  #24 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #25 (line in Coconut source)
from prelude.Control.Lens.Setter import over  #26 (line in Coconut source)
from prelude.Control.Lens.Setter import iover  #26 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #27 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedTraversal  #27 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #27 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #28 (line in Coconut source)


def traversal(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any]) -> Traversal:  #31 (line in Coconut source)
    """
    traversal :: ((a -> f b) -> s -> f t) -> Traversal s t a b
    -- a traversal from a function like traverse
    """  #35 (line in Coconut source)
    return _coconut_partial(plain, func)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traversal)  #31 (line in Coconut source)


_elements: Traversal = _coconut_partial(plain, _traverse)  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def traversed(k: T.Any) -> T.Any:  #42 (line in Coconut source)
    """
    traversed :: Traversable t => IndexedTraversal Int (t a) (t b) a b
    -- every element of any Traversable (lists, tuples, Maybe, mappings'
    --  values, ...), by position
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of((indexing(_elements) if (isinstance)(k, Indexed) else _elements))(k)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traversed)  #42 (line in Coconut source)


traversed64 = traversed  #51 (line in Coconut source)


def indexing(l: Traversal) -> IndexedTraversal:  #54 (line in Coconut source)
    """
    indexing :: Traversal s t a b -> IndexedTraversal Int s t a b
    -- numbers the foci of l from 0
    """  #58 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: (k(n, x) for n, (_, x) in enumerate(xs)))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexing)  #54 (line in Coconut source)


indexing64 = indexing  #62 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _both(k: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> T.Any:  #65 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(k, k, p)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def both(k: T.Any) -> T.Any:  #68 (line in Coconut source)
    """
    both :: Bitraversable r => Traversal (r a a) (r b b) a b
    -- both elements of a pair (or what's in an Either)
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(plain)(_both, k)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(both)  #68 (line in Coconut source)


both1 = both  #76 (line in Coconut source)

#: traverse1 :: Traversable1 t => IndexedTraversal1 Int (t a) (t b) a b
#: -- every element of something that has to have one
traverse1 = traversed  #80 (line in Coconut source)


def beside(l: Traversal, r: Traversal) -> Traversal:  #83 (line in Coconut source)
    """
    beside :: Bitraversable r => Traversal s t a b -> Traversal s' t' a b -> Traversal (r s s') (r t t') a b
    -- l's foci in the first element of a pair, and r's in the second
    """  #87 (line in Coconut source)
    return lambda k: together(lambda funcs, p: bitraverse(funcs[0], funcs[1], p), l(k), r(k))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beside)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def ignored(k: T.Any) -> T.Any:  #91 (line in Coconut source)
    """
    ignored :: Applicative f => pafb -> s -> f s
    -- no foci at all
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(plain)(lambda _, s: pure(s), k)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignored)  #91 (line in Coconut source)


def failing(l: Traversal, r: Traversal) -> Traversal:  #99 (line in Coconut source)
    """
    failing :: Traversal s t a b -> Traversal s t a b -> Traversal s t a b
    -- l, or r if l has no foci
    """  #103 (line in Coconut source)
    return lambda k: together(lambda funcs, s: funcs[0](s) if has(l, s) else funcs[1](s), l(k), r(k))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing)  #99 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def deepOf(structure: Traversal, l: Traversal) -> Traversal:  #107 (line in Coconut source)
    """
    deepOf :: Traversal s t s t -> Traversal s t a b -> Traversal s t a b
    -- the foci of l in the outermost parts of a structure that have any
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(failing)(l, lambda k: lambda s: applied(structure, deepOf(structure, l)(k), s))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deepOf)  #107 (line in Coconut source)


def taking(n: int, l: Traversal) -> Traversal:  #115 (line in Coconut source)
    """
    taking :: Int -> Traversal s t a a -> Traversal s t a a
    -- only the first n foci of l
    """  #119 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: starmap(k, _coconut_iter_getitem(xs, _coconut.slice(None, max(0, n)))))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taking)  #115 (line in Coconut source)


def dropping(n: int, l: Traversal) -> Traversal:  #123 (line in Coconut source)
    """
    dropping :: Int -> Traversal s t a a -> Traversal s t a a
    -- all but the first n foci of l
    """  #127 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: (pure(x) if j < n else k(i, x) for j, (i, x) in enumerate(xs)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropping)  #123 (line in Coconut source)


def elementsOf(l: Traversal, pred: _coconut.typing.Callable[[int], bool]) -> IndexedTraversal:  #131 (line in Coconut source)
    """
    elementsOf :: Traversal s t a a -> (Int -> Bool) -> IndexedTraversal Int s t a a
    -- the foci of l at the positions that satisfy pred
    """  #135 (line in Coconut source)
    return _coconut_lambda_partial(onFoci, l, lambda k, xs: (k(j, x) if pred(j) else pure(x) for j, (_, x) in enumerate(xs)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementsOf)  #131 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def elements(pred: _coconut.typing.Callable[[int], bool]) -> IndexedTraversal:  #139 (line in Coconut source)
    """
    elements :: Traversable t => (Int -> Bool) -> IndexedTraversal' Int (t a) a
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(elementsOf)(traversed, pred)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def elementOf(l: Traversal, n: int) -> IndexedTraversal:  #146 (line in Coconut source)
    """
    elementOf :: Traversal s t a a -> Int -> IndexedTraversal Int s t a a
    -- the nth focus of l, from 0
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(elementsOf)(l, (_coconut_complex_partial(_coconut.operator.eq, {1: n}, 2, ())))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementOf)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def element(n: int) -> IndexedTraversal:  #154 (line in Coconut source)
    """
    element :: Traversable t => Int -> IndexedTraversal' Int (t a) a
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(elementOf)(traversed, n)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(element)  #154 (line in Coconut source)


class _Unfocused(_coconut.typing.NamedTuple("_Unfocused", [("name", 'str'), ("val", 'T.Any')]), Polymorphic):  #161 (line in Coconut source)
    """
    What a lens onto something that turned out not to be there gives: like
    pure(val), since there's nothing to set, but an error to look at.
    """  #165 (line in Coconut source)

    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('name', 'val')  #161 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #161 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #161 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        name: str  #161 (line in Coconut source)
        val: T.Any  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, val,) = _coconut.data_field_getters(2)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)

    @_coconut_tco  #167 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #167 (line in Coconut source)
        if _contravariant(example):  #168 (line in Coconut source)
            raise EmptyStructure(f"{self.name}: empty traversal")  #169 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #170 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #172 (line in Coconut source)
        return _Unfocused(self.name, func(self.val))  #172 (line in Coconut source)


    @_coconut_tco  #174 (line in Coconut source)
    def __ap__(self, other: T.Any) -> T.Any:  #174 (line in Coconut source)
        if not (isinstance)(other, Polymorphic):  #175 (line in Coconut source)
            return _coconut_tail_call_of(ap)((asTypeOf)(self, other), other)  #175 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(self.val, other)  #175 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'val'))  #175 (line in Coconut source)

def _one_focus(name: str, n: int, l: Traversal) -> Lens:  #178 (line in Coconut source)
    """The nth focus of l (only the first or the last, 0 or -1), as a lens."""  #179 (line in Coconut source)
    return _coconut_partial(onFoci, l, _coconut_partial(_run_one, name, n))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_focus)  #178 (line in Coconut source)


def _run_one(name: str, n: int, k: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> _coconut.typing.Iterable[T.Any]:  #183 (line in Coconut source)
    found = list(_coconut_iter_getitem(xs, _coconut.slice(None, 1)) if n == 0 else xs)  #184 (line in Coconut source)
    return [pure(x) for _, x in found[:-1]] + [k(*found[-1]) if found else _Unfocused(name, None),]  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_one)  #183 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def singular(l: Traversal) -> Lens:  #188 (line in Coconut source)
    """
    singular :: Traversal s t a a -> Lens s t a a
    -- a traversal as a lens onto its first focus, which has to exist to
    --  look at it (setting it does nothing if it doesn't)
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(_one_focus)("singular", 0, l)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singular)  #188 (line in Coconut source)


unsafeSingular = singular  #197 (line in Coconut source)

#: head1 :: Traversable1 t => Lens' (t a) a
#: -- the first element of something that has to have one, such as a NonEmpty
head1: Lens = _one_focus("head1", 0, traversed)  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)

#: last1 :: Traversable1 t => Lens' (t a) a
last1: Lens = _one_focus("last1", -1, traversed)  #204 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #204 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def partsOf(l: Traversal) -> Lens:  #207 (line in Coconut source)
    """
    partsOf :: Traversal s t a a -> Lens s t [a] [a]
    -- all the foci of l as one list, so that they can be sorted, reversed, ...:
    --  ((3, 1), 2) |> partsOf(beside(both, ident)) %~ sorted == ((1, 2), 3); if it's set to a shorter
    --  list, the rest of the foci are left alone, and any extras are ignored
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(toListOf, l), _coconut_partial(refill, l))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partsOf)  #207 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _refill_all(l: Traversal, s: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #217 (line in Coconut source)
    new = list(xs)  #218 (line in Coconut source)
    if len(new) < len(toListOf(l, s)):  #219 (line in Coconut source)
        raise ValueError("unsafePartsOf: not enough elements were supplied")  #220 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, new)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refill_all)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def unsafePartsOf(l: Traversal) -> Lens:  #224 (line in Coconut source)
    """
    unsafePartsOf :: Traversal s t a b -> Lens s t [a] [b]
    -- partsOf, but it has to be set to a list of at least the same length
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(toListOf, l), _coconut_partial(_refill_all, l))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafePartsOf)  #224 (line in Coconut source)


partsOf_ = partsOf  #232 (line in Coconut source)
unsafePartsOf_ = unsafePartsOf  #233 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _iparts(l: IndexedTraversal, k: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #236 (line in Coconut source)
    _coconut_where_pairs_0 = list(foci_from(l, (), s))  #238 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(_coconut_partial(refill, l, s), k([i for i, _ in _coconut_where_pairs_0], [x for _, x in _coconut_where_pairs_0]))  #237 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iparts)  #236 (line in Coconut source)


def ipartsOf(l: IndexedTraversal) -> IndexedTraversal:  #241 (line in Coconut source)
    """
    ipartsOf :: IndexedTraversal i s t a a -> IndexedLens [i] s t [a] [a]
    """  #244 (line in Coconut source)
    return _coconut_partial(withIndices, _coconut_partial(_iparts, l))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ipartsOf)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _with_hole(l: Traversal, s: T.Any, xs: T.List[T.Any], i: int, new: T.Any) -> T.Any:  #248 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, [*xs[:i], new, *xs[i + 1:]])  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_hole)  #248 (line in Coconut source)


def holesOf(l: Traversal, s: T.Any) -> T.List[Store[T.Any, T.Any]]:  #252 (line in Coconut source)
    """
    holesOf :: Traversal s t a a -> s -> [Store a t]
    -- for each focus of l, a Store of it that rebuilds s with just that one
    --  changed: [peek(0, hole) for hole in holesOf(traversed, [1, 2])]
    --  == [[0, 2], [1, 0]]
    """  #258 (line in Coconut source)
    xs = toListOf(l, s)  #259 (line in Coconut source)
    return [Store(_coconut_partial(_with_hole, l, s, xs, i), x) for i, x in enumerate(xs)]  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holesOf)  #252 (line in Coconut source)


holes1Of = holesOf  #263 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def _at_end(choose: _coconut.typing.Callable[..., T.Any], k: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: _Mapping[T.Any, T.Any]) -> T.Any:  #266 (line in Coconut source)
    if not s:  #267 (line in Coconut source)
        return _coconut_tail_call_of(pure)(s)  #268 (line in Coconut source)
    key: T.Any = choose(s)  #269 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda x: type(s)({**s, key: x}), k(key, s[key]))  # type: ignore  #270 (line in Coconut source)


#: traverseMin :: TraverseMin k m => IndexedTraversal' k (m v) v
#: -- the value of a mapping's smallest key
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_end)  #266 (line in Coconut source)


traverseMin: IndexedTraversal = _coconut_partial(withIndices, _coconut_partial(_at_end, min))  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)

#: traverseMax :: TraverseMax k m => IndexedTraversal' k (m v) v
#: -- the value of a mapping's largest key
traverseMax: IndexedTraversal = _coconut_partial(withIndices, _coconut_partial(_at_end, max))  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)


# Using traversals:


@_coconut_tco  #285 (line in Coconut source)
def traverseOf(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #285 (line in Coconut source)
    """
    traverseOf :: Applicative f => Traversal s t a b -> (a -> f b) -> s -> f t
    (%%~) = traverseOf
    -- runs an effectful function on every focus
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, func, s)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseOf)  #285 (line in Coconut source)


mapMOf = traverseOf  #294 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def forOf(l: Traversal, s: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #297 (line in Coconut source)
    """
    forOf :: Applicative f => Traversal s t a b -> s -> (a -> f b) -> f t
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, func, s)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forOf)  #297 (line in Coconut source)


forMOf = forOf  #304 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def sequenceAOf(l: Traversal, s: T.Any) -> T.Any:  #307 (line in Coconut source)
    """
    sequenceAOf :: Applicative f => Traversal s t (f b) b -> s -> f t
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, ident, s)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceAOf)  #307 (line in Coconut source)


sequenceOf = sequenceAOf  #314 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def itraverseOf(l: IndexedTraversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #317 (line in Coconut source)
    """
    itraverseOf :: Applicative f => IndexedTraversal i s t a b -> (i -> a -> f b) -> s -> f t
    (%%@~) = itraverseOf
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(applied)(l, Indexed(func), s)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itraverseOf)  #317 (line in Coconut source)


imapMOf = itraverseOf  #325 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def iforOf(l: IndexedTraversal, s: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #328 (line in Coconut source)
    """
    iforOf :: Applicative f => IndexedTraversal i s t a b -> s -> (i -> a -> f b) -> f t
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(itraverseOf)(l, func, s)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforOf)  #328 (line in Coconut source)


iforMOf = iforOf  #335 (line in Coconut source)


def transposeOf(l: Traversal, s: T.Any) -> T.List[T.Any]:  #338 (line in Coconut source)
    """
    transposeOf :: Traversal s t [a] a -> s -> [t]
    -- transposeOf(traversed, [[1, 2], [3, 4]]) == [[1, 3], [2, 4]]
    """  #342 (line in Coconut source)
    return list(applied(l, ZipList, s).getZipList)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transposeOf)  #338 (line in Coconut source)


def mapAccumLOf(l: Traversal, func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], init: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #346 (line in Coconut source)
    """
    mapAccumLOf :: Traversal s t a b -> (acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    -- updates the foci from left to right, passing along an accumulator
    """  #350 (line in Coconut source)
    _coconut_where_acc_0, _coconut_where_new_0 = mapAccumL(func, init, toListOf(l, s))  #352 (line in Coconut source)


    return (_coconut_where_acc_0, refill(l, s, _coconut_where_new_0))  #351 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumLOf)  #346 (line in Coconut source)


def mapAccumROf(l: Traversal, func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], init: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #355 (line in Coconut source)
    """
    mapAccumROf :: Traversal s t a b -> (acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    """  #358 (line in Coconut source)
    _coconut_where_acc_1, _coconut_where_new_1 = mapAccumR(func, init, toListOf(l, s))  #360 (line in Coconut source)


    return (_coconut_where_acc_1, refill(l, s, _coconut_where_new_1))  #359 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumROf)  #355 (line in Coconut source)


def imapAccumLOf(l: IndexedTraversal, func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], init: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #363 (line in Coconut source)
    """
    imapAccumLOf :: IndexedTraversal i s t a b -> (i -> acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    """  #366 (line in Coconut source)
    if TYPE_CHECKING:  #367 (line in Coconut source)
        _coconut_lambda_0 = (lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #367 (line in Coconut source)
    else:  #367 (line in Coconut source)
        @_coconut_tco  #367 (line in Coconut source)
        @_coconut_match_params('2 z, _coconut_match_arg_1')  #367 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #367 (line in Coconut source)
            _coconut_match_check_0 = False  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_sentinel  #367 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #367 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #367 (line in Coconut source)
                z = _coconut_sentinel  #367 (line in Coconut source)
                i = _coconut_sentinel  #367 (line in Coconut source)
                x = _coconut_sentinel  #367 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #367 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #367 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("z" not in _coconut_match_kwargs):  #367 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_args[0]  #367 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #367 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #367 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_0[0]  #367 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[1]  #367 (line in Coconut source)
                    if not _coconut_match_kwargs:  #367 (line in Coconut source)
                        _coconut_match_check_0 = True  #367 (line in Coconut source)
            if _coconut_match_check_0:  #367 (line in Coconut source)
                z = _coconut_match_set_name_z  #367 (line in Coconut source)
                i = _coconut_match_set_name_i  #367 (line in Coconut source)
                x = _coconut_match_set_name_x  #367 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #367 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'acc, new = mapAccumL((def (z, (i, x)) => func(i, z, x)), init, list(foci_from(l, (), s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #367 (line in Coconut source)
            if _coconut_match_check_0 is False:  #367 (line in Coconut source)
                raise _coconut_FunctionMatchError('acc, new = mapAccumL((def (z, (i, x)) => func(i, z, x)), init, list(foci_from(l, (), s)))', _coconut_match_args, _coconut_match_kwargs)  #367 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, z, x)  #367 (line in Coconut source)

    _coconut_where_acc_2, _coconut_where_new_2 = mapAccumL((((lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), init, list(foci_from(l, (), s)))  #368 (line in Coconut source)


    return (_coconut_where_acc_2, refill(l, s, _coconut_where_new_2))  #367 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapAccumLOf)  #363 (line in Coconut source)


def imapAccumROf(l: IndexedTraversal, func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], init: T.Any, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #371 (line in Coconut source)
    """
    imapAccumROf :: IndexedTraversal i s t a b -> (i -> acc -> a -> (acc, b)) -> acc -> s -> (acc, t)
    """  #374 (line in Coconut source)
    if TYPE_CHECKING:  #375 (line in Coconut source)
        _coconut_lambda_1 = (lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #375 (line in Coconut source)
    else:  #375 (line in Coconut source)
        @_coconut_tco  #375 (line in Coconut source)
        @_coconut_match_params('2 z, _coconut_match_arg_1')  #375 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #375 (line in Coconut source)
            _coconut_match_check_1 = False  #375 (line in Coconut source)
            if TYPE_CHECKING:  #375 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_sentinel  #375 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #375 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #375 (line in Coconut source)
                z = _coconut_sentinel  #375 (line in Coconut source)
                i = _coconut_sentinel  #375 (line in Coconut source)
                x = _coconut_sentinel  #375 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #375 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #375 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("z" not in _coconut_match_kwargs):  #375 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_args[0]  #375 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #375 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #375 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_1[0]  #375 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[1]  #375 (line in Coconut source)
                    if not _coconut_match_kwargs:  #375 (line in Coconut source)
                        _coconut_match_check_1 = True  #375 (line in Coconut source)
            if _coconut_match_check_1:  #375 (line in Coconut source)
                z = _coconut_match_set_name_z  #375 (line in Coconut source)
                i = _coconut_match_set_name_i  #375 (line in Coconut source)
                x = _coconut_match_set_name_x  #375 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #375 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'acc, new = mapAccumR((def (z, (i, x)) => func(i, z, x)), init, list(foci_from(l, (), s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #375 (line in Coconut source)
            if _coconut_match_check_1 is False:  #375 (line in Coconut source)
                raise _coconut_FunctionMatchError('acc, new = mapAccumR((def (z, (i, x)) => func(i, z, x)), init, list(foci_from(l, (), s)))', _coconut_match_args, _coconut_match_kwargs)  #375 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, z, x)  #375 (line in Coconut source)

    _coconut_where_acc_3, _coconut_where_new_3 = mapAccumR((((lambda z, _coconut_lambda_arg_1: ([(func(i, z, x)) for [i, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), init, list(foci_from(l, (), s)))  #376 (line in Coconut source)


    return (_coconut_where_acc_3, refill(l, s, _coconut_where_new_3))  #375 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapAccumROf)  #371 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def scanl1Of(l: Traversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #379 (line in Coconut source)
    """
    scanl1Of :: Traversal s t a a -> (a -> a -> a) -> s -> t
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, scan(func, toListOf(l, s)))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1Of)  #379 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def scanr1Of(l: Traversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #386 (line in Coconut source)
    """
    scanr1Of :: Traversal s t a a -> (a -> a -> a) -> s -> t
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(refill)(l, s, list(scan(lambda acc, x: func(x, acc), toListOf(l, s)[::-1]))[::-1])  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1Of)  #386 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def failover(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> Maybe[T.Any]:  #393 (line in Coconut source)
    """
    failover :: Alternative m => Traversal s t a b -> (a -> b) -> s -> m t
    -- over, but Nothing if there are no foci
    """  #397 (line in Coconut source)
    if has(l, s):  #398 (line in Coconut source)
        return _coconut_tail_call_of(Just)(over(l, func, s))  #398 (line in Coconut source)
    return nothing  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failover)  #393 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def ifailover(l: IndexedTraversal, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> Maybe[T.Any]:  #401 (line in Coconut source)
    """
    ifailover :: Alternative m => IndexedTraversal i s t a b -> (i -> a -> b) -> s -> m t
    """  #404 (line in Coconut source)
    if has(l, s):  #405 (line in Coconut source)
        return _coconut_tail_call_of(Just)(iover(l, func, s))  #405 (line in Coconut source)
    return nothing  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifailover)  #401 (line in Coconut source)


cloneTraversal = ident  #408 (line in Coconut source)
cloneIndexedTraversal = ident  #409 (line in Coconut source)
cloneIndexPreservingTraversal = ident  #410 (line in Coconut source)
confusing = ident  #411 (line in Coconut source)


__all__ = [  #414 (line in Coconut source)
    "traversal",  #415 (line in Coconut source)
    "traversed",  #416 (line in Coconut source)
    "traversed64",  #417 (line in Coconut source)
    "indexing",  #418 (line in Coconut source)
    "indexing64",  #419 (line in Coconut source)
    "both",  #420 (line in Coconut source)
    "both1",  #421 (line in Coconut source)
    "traverse1",  #422 (line in Coconut source)
    "head1",  #423 (line in Coconut source)
    "last1",  #424 (line in Coconut source)
    "beside",  #425 (line in Coconut source)
    "ignored",  #426 (line in Coconut source)
    "failing",  #427 (line in Coconut source)
    "deepOf",  #428 (line in Coconut source)
    "taking",  #429 (line in Coconut source)
    "dropping",  #430 (line in Coconut source)
    "elementsOf",  #431 (line in Coconut source)
    "elements",  #432 (line in Coconut source)
    "elementOf",  #433 (line in Coconut source)
    "element",  #434 (line in Coconut source)
    "singular",  #435 (line in Coconut source)
    "unsafeSingular",  #436 (line in Coconut source)
    "partsOf",  #437 (line in Coconut source)
    "unsafePartsOf",  #438 (line in Coconut source)
    "partsOf_",  #439 (line in Coconut source)
    "unsafePartsOf_",  #440 (line in Coconut source)
    "ipartsOf",  #441 (line in Coconut source)
    "holesOf",  #442 (line in Coconut source)
    "holes1Of",  #443 (line in Coconut source)
    "traverseMin",  #444 (line in Coconut source)
    "traverseMax",  #445 (line in Coconut source)
    "traverseOf",  #446 (line in Coconut source)
    "mapMOf",  #447 (line in Coconut source)
    "forOf",  #448 (line in Coconut source)
    "forMOf",  #449 (line in Coconut source)
    "sequenceAOf",  #450 (line in Coconut source)
    "sequenceOf",  #451 (line in Coconut source)
    "itraverseOf",  #452 (line in Coconut source)
    "imapMOf",  #453 (line in Coconut source)
    "iforOf",  #454 (line in Coconut source)
    "iforMOf",  #455 (line in Coconut source)
    "transposeOf",  #456 (line in Coconut source)
    "mapAccumLOf",  #457 (line in Coconut source)
    "mapAccumROf",  #458 (line in Coconut source)
    "imapAccumLOf",  #459 (line in Coconut source)
    "imapAccumROf",  #460 (line in Coconut source)
    "scanl1Of",  #461 (line in Coconut source)
    "scanr1Of",  #462 (line in Coconut source)
    "failover",  #463 (line in Coconut source)
    "ifailover",  #464 (line in Coconut source)
    "cloneTraversal",  #465 (line in Coconut source)
    "cloneIndexedTraversal",  #466 (line in Coconut source)
    "cloneIndexPreservingTraversal",  #467 (line in Coconut source)
    "confusing"]  #468 (line in Coconut source)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x819bc8bf

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/Control/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens: van Laarhoven lenses and traversals (the core of the lens
and microlens packages).

A lens or traversal is a function k => (s => f t): given a function from
the focus to some Functor (Applicative, for traversals), it rebuilds the
whole structure inside that functor. They compose with Coconut's .., in
the same order as Haskell's (.):

    (1, (2, 3)) ^. _2 .. _1 == 2
    (1, (2, 3)) |> (_2 .. _1) .~ 5 == (1, (5, 3))
    [1, 2, 3] |> traversed %~ (.*10) == [10, 20, 30]
    [(1, "a"), (2, "b")] ^.. traversed .. _2 == ["a", "b"]

Custom operators bind more loosely than .. but more tightly than |>, so
s |> l .~ x reads like Haskell's s & l .~ x. Field lenses for data types
come from field(name) or makeLenses(cls).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)
import types as _types  #21 (line in Coconut source)

from prelude.base.classes import fmap  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.classes import liftA2  #23 (line in Coconut source)
from prelude.base.classes import asTypeOf  #23 (line in Coconut source)
from prelude.base.classes import mappend  #23 (line in Coconut source)
from prelude.base.classes import mempty  #23 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.foldable import traverse  #25 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #26 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #27 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    Lens: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]'  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    Lens = _coconut_type_alias('Lens', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]]', _coconut.globals())  #30 (line in Coconut source)

if TYPE_CHECKING:  #31 (line in Coconut source)
    Traversal: _coconut.typing.TypeAlias = 'Lens'  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    Traversal = _coconut_type_alias('Traversal', 'Lens', _coconut.globals())  #31 (line in Coconut source)

Getter = Lens  #32 (line in Coconut source)
Setter = Lens  #33 (line in Coconut source)


def _run_identity(x: T.Any) -> T.Any:  #36 (line in Coconut source)
    return ((asTypeOf)(x, Identity(None))).runIdentity  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_identity)  #36 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def _get_const(x: T.Any, example: T.Any) -> T.Any:  #40 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), ((asTypeOf)(x, Const(example))).getConst, example)  #41 (line in Coconut source)


# Building optics:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_const)  #40 (line in Coconut source)


def lens(getter: _coconut.typing.Callable[[T.Any], T.Any], setter: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Lens:  #47 (line in Coconut source)
    """
    lens :: (s -> a) -> (s -> b -> t) -> Lens s t a b
    -- lens(getter, setter), where setter(s, b) returns s with its focus set to b
    """  #51 (line in Coconut source)
    return lambda k: lambda s: (fmap)(lambda b: setter(s, b), k(getter(s)))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lens)  #47 (line in Coconut source)


def sets(modify: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any]) -> Setter:  #55 (line in Coconut source)
    """
    sets :: ((a -> b) -> s -> t) -> Setter s t a b
    -- sets(fmap) is mapped
    """  #59 (line in Coconut source)
    return lambda k: lambda s: Identity(modify(lambda x: _run_identity(k(x)), s))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sets)  #55 (line in Coconut source)


def to(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Getter:  #63 (line in Coconut source)
    """
    to :: (s -> a) -> Getter s a
    -- a read-only lens: view(to(len), "abc") == 3
    """  #67 (line in Coconut source)
    return lambda k: lambda s: k(func(s))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(to)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def field(name: str) -> Lens:  #71 (line in Coconut source)
    """
    field :: String -> Lens' s a
    -- a lens onto an attribute of a data type (or namedtuple), set with _replace
    """  #75 (line in Coconut source)
    return _coconut_tail_call(lens, lambda s: getattr(s, name), lambda s, b: s._replace(**{name: b}))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #71 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def makeLenses(cls: type) -> T.Any:  #79 (line in Coconut source)
    """
    makeLenses :: type -> lenses
    -- a namespace with a field lens for each field of a data type:
    --  Point_ = makeLenses(Point); Point(1, 2) ^. Point_.x == 1
    """  #84 (line in Coconut source)
    return _coconut_tail_call(_types.SimpleNamespace, **{name: field(name) for name in cls._fields})  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeLenses)  #79 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _set_index(s: T.Any, i: T.Any, b: T.Any) -> T.Any:  #88 (line in Coconut source)
    if hasattr(s, "_replace"):  #89 (line in Coconut source)
        return _coconut_tail_call(s._replace, **{s._fields[i]: b})  #89 (line in Coconut source)
    return type(s)(s[:i]) + type(s)((b,)) + type(s)(s[i + 1:])  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_index)  #88 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _index_lens(i: int) -> Lens:  #92 (line in Coconut source)
    return _coconut_tail_call(lens, _coconut.operator.itemgetter((i)), _coconut_complex_partial(_set_index, {1: i}, 3, ()))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_lens)  #92 (line in Coconut source)


_1: Lens = _index_lens(0)  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
_2: Lens = _index_lens(1)  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
_3: Lens = _index_lens(2)  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
_4: Lens = _index_lens(3)  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
_5: Lens = _index_lens(4)  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _set_key(s: T.Any, key: T.Any, b: T.Any) -> T.Any:  #103 (line in Coconut source)
    if hasattr(s, "keys"):  #104 (line in Coconut source)
        return _coconut_tail_call(type(s), {**s, key: b})  #104 (line in Coconut source)
    return _coconut_tail_call(_set_index, s, key, b)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_key)  #103 (line in Coconut source)


def ix(key: T.Any) -> Traversal:  #107 (line in Coconut source)
    """
    ix :: Index m -> Traversal' m (IxValue m)
    -- a traversal onto the element at key (an index of a sequence or a
    --  key of a mapping), if there is one
    """  #112 (line in Coconut source)
    return lambda k: lambda s: ((fmap)(_coconut_partial(_set_key, s, key), k(s[key])) if (key in s if hasattr(s, "keys") else -len(s) <= key < len(s)) else pure(s))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ix)  #107 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _set_at(s: T.Any, key: T.Any, m: Maybe) -> T.Any:  #120 (line in Coconut source)
    if (isinstance)(m, Just):  #121 (line in Coconut source)
        return _coconut_tail_call(type(s), {**s, key: m.x})  #121 (line in Coconut source)
    return _coconut_tail_call(type(s), {k: v for k, v in s.items() if k != key})  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_at)  #120 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def at(key: T.Any) -> Lens:  #124 (line in Coconut source)
    """
    at :: Index m -> Lens' m (Maybe (IxValue m))
    -- a lens onto the value at key in a mapping, as a Maybe; setting
    --  Nothing deletes the key
    """  #129 (line in Coconut source)
    return _coconut_tail_call(lens, lambda s: Just(s[key]) if key in s else nothing, _coconut_complex_partial(_set_at, {1: key}, 3, ()))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #124 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def traversed(k: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #133 (line in Coconut source)
    """
    traversed :: Traversable t => Traversal (t a) (t b) a b
    -- every element of any Traversable (lists, tuples, Maybe, mappings'
    --  values, ...)
    """  #138 (line in Coconut source)
    return _coconut_tail_call(_coconut_partial, traverse, k)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traversed)  #133 (line in Coconut source)


each = traversed  #142 (line in Coconut source)


def both(k: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #145 (line in Coconut source)
    """
    both :: Traversal (a, a) (b, b) a b
    -- both elements of a pair
    """  #149 (line in Coconut source)
    @_coconut_tco  #150 (line in Coconut source)
    @_coconut_mark_as_match  #150 (line in Coconut source)
    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
        _coconut_match_check_0 = False  #150 (line in Coconut source)
        _coconut_match_temp_0 = False  #150 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #150 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_sentinel  #150 (line in Coconut source)
        if TYPE_CHECKING:  #150 (line in Coconut source)
            a = _coconut_sentinel  #150 (line in Coconut source)
            b = _coconut_sentinel  #150 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #150 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #150 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #150 (line in Coconut source)
        if _coconut.len(_coconut_match_args) == 1:  #150 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #150 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #150 (line in Coconut source)
                _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #150 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_1[0]  #150 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_1[1]  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_0 = True  #150 (line in Coconut source)
        if _coconut_match_check_0:  #150 (line in Coconut source)
            if _coconut_match_set_name_a is not _coconut_sentinel:  #150 (line in Coconut source)
                a = _coconut_match_set_name_a  #150 (line in Coconut source)
            if _coconut_match_set_name_b is not _coconut_sentinel:  #150 (line in Coconut source)
                b = _coconut_match_set_name_b  #150 (line in Coconut source)
        if _coconut_match_check_0 and (_coconut_match_temp_0):  #150 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b)) => liftA2((x, y) => (x, y), k(a), k(b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
        if _coconut_match_check_0 is False:  #150 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b)) => liftA2((x, y) => (x, y), k(a), k(b))', _coconut_match_args)  #150 (line in Coconut source)
        return _coconut_tail_call(liftA2, lambda x, y: (x, y), k(a), k(b))  #150 (line in Coconut source)

    return _coconut_lambda_0  #150 (line in Coconut source)


#: mapped :: Functor f => Setter (f a) (f b) a b
#: -- every element of any Functor (only for setting)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(both)  #145 (line in Coconut source)


mapped: Setter = sets(fmap)  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)


def filtered(pred: _coconut.typing.Callable[[T.Any], bool]) -> Traversal:  #158 (line in Coconut source)
    """
    filtered :: (a -> Bool) -> Traversal' a a
    -- focuses on its input only if it satisfies pred (use after a traversal)
    """  #162 (line in Coconut source)
    return lambda k: lambda x: k(x) if pred(x) else pure(x)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filtered)  #158 (line in Coconut source)


def _prism_apply(match_: _coconut.typing.Callable[[T.Any], Maybe], build: _coconut.typing.Callable[[T.Any], T.Any], k: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #166 (line in Coconut source)
    _coconut_where_m_0 = match_(s)  #170 (line in Coconut source)


    return (fmap)(build, k(_coconut_where_m_0.x)) if (isinstance)(_coconut_where_m_0, Just) else pure(s)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prism_apply)  #166 (line in Coconut source)


def prism_(build: _coconut.typing.Callable[[T.Any], T.Any], match_: _coconut.typing.Callable[[T.Any], Maybe]) -> Traversal:  #173 (line in Coconut source)
    """
    prism' :: (b -> s) -> (s -> Maybe a) -> Prism s s a b
    -- a traversal onto zero or one value (here, prisms are traversals,
    --  so there's no review)
    """  #178 (line in Coconut source)
    return lambda k: _coconut_partial(_prism_apply, match_, build, k)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prism_)  #173 (line in Coconut source)


_Just: Traversal = prism_(Just, lambda m: m if (isinstance)(m, Just) else nothing)  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)
_Left: Traversal = prism_(Left, lambda e: Just(e.x) if (isinstance)(e, Left) else nothing)  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)
_Right: Traversal = prism_(Right, lambda e: Just(e.x) if (isinstance)(e, Right) else nothing)  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)


# Using optics:


def view(l: Getter, s: T.Any) -> T.Any:  #190 (line in Coconut source)
    """
    view :: Getter s a -> s -> a
    (^.) = flip view
    -- on a traversal, view mappends all the foci together
    """  #195 (line in Coconut source)
    return l(Const)(s).getConst  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(view)  #190 (line in Coconut source)


def views(l: Getter, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #199 (line in Coconut source)
    """
    views :: Getter s a -> (a -> r) -> s -> r
    """  #202 (line in Coconut source)
    return l(_coconut_base_compose(func, (Const, 0, False)))(s).getConst  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(views)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def over(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #206 (line in Coconut source)
    """
    over :: Setter s t a b -> (a -> b) -> s -> t
    (%~) = over
    """  #210 (line in Coconut source)
    return _coconut_tail_call(_run_identity, l(_coconut_base_compose(func, (Identity, 0, False)))(s))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #206 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def set(l: Setter, b: T.Any, s: T.Any) -> T.Any:  #214 (line in Coconut source)
    """
    set :: Setter s t a b -> b -> s -> t
    (.~) = set
    """  #218 (line in Coconut source)
    return _coconut_tail_call(over, l, const(b), s)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set)  #214 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def toListOf(l: Traversal, s: T.Any) -> T.List[T.Any]:  #222 (line in Coconut source)
    """
    toListOf :: Traversal s t a b -> s -> [a]
    (^..) = flip toListOf
    """  #226 (line in Coconut source)
    return _coconut_tail_call(_get_const, l(lambda x: Const([x,]))(s), [])  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListOf)  #222 (line in Coconut source)


def foldMapOf(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #230 (line in Coconut source)
    """
    foldMapOf :: Monoid m => Traversal s t a b -> (a -> m) -> s -> m
    """  #233 (line in Coconut source)
    return reduce(mappend, (fmap)(func, toListOf(l, s)), mempty)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapOf)  #230 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def preview(l: Traversal, s: T.Any) -> Maybe:  #237 (line in Coconut source)
    """
    preview :: Traversal s t a b -> s -> Maybe a
    (^?) = flip preview
    -- the first focus, if there is one
    """  #242 (line in Coconut source)
    return _coconut_tail_call(((lambda xs: Just(xs[0]) if xs else nothing)), toListOf(l, s))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(preview)  #237 (line in Coconut source)


firstOf = preview  #246 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def lastOf(l: Traversal, s: T.Any) -> Maybe:  #249 (line in Coconut source)
    """
    lastOf :: Traversal s t a b -> s -> Maybe a
    """  #252 (line in Coconut source)
    return _coconut_tail_call(((lambda xs: Just(xs[-1]) if xs else nothing)), toListOf(l, s))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastOf)  #249 (line in Coconut source)


def has(l: Traversal, s: T.Any) -> bool:  #256 (line in Coconut source)
    """
    has :: Traversal s t a b -> s -> Bool
    """  #259 (line in Coconut source)
    return bool(toListOf(l, s))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(has)  #256 (line in Coconut source)


def lengthOf(l: Traversal, s: T.Any) -> int:  #263 (line in Coconut source)
    """
    lengthOf :: Traversal s t a b -> s -> Int
    """  #266 (line in Coconut source)
    return len(toListOf(l, s))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lengthOf)  #263 (line in Coconut source)


def sumOf(l: Traversal, s: T.Any) -> T.Any:  #270 (line in Coconut source)
    """
    sumOf :: Num a => Traversal s t a b -> s -> a
    """  #273 (line in Coconut source)
    return sum(toListOf(l, s))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumOf)  #270 (line in Coconut source)


def productOf(l: Traversal, s: T.Any) -> T.Any:  #277 (line in Coconut source)
    """
    productOf :: Num a => Traversal s t a b -> s -> a
    """  #280 (line in Coconut source)
    return reduce((_coconut.operator.mul), toListOf(l, s), 1)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productOf)  #277 (line in Coconut source)


def anyOf(l: Traversal, pred: _coconut.typing.Callable[[T.Any], bool], s: T.Any) -> bool:  #284 (line in Coconut source)
    """
    anyOf :: Traversal s t a b -> (a -> Bool) -> s -> Bool
    """  #287 (line in Coconut source)
    return any((pred(x) for x in toListOf(l, s)))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anyOf)  #284 (line in Coconut source)


def allOf(l: Traversal, pred: _coconut.typing.Callable[[T.Any], bool], s: T.Any) -> bool:  #291 (line in Coconut source)
    """
    allOf :: Traversal s t a b -> (a -> Bool) -> s -> Bool
    """  #294 (line in Coconut source)
    return all((pred(x) for x in toListOf(l, s)))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allOf)  #291 (line in Coconut source)


def elemOf(l: Traversal, x: T.Any, s: T.Any) -> bool:  #298 (line in Coconut source)
    """
    elemOf :: Eq a => Traversal s t a b -> a -> s -> Bool
    """  #301 (line in Coconut source)
    return x in toListOf(l, s)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemOf)  #298 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def maximumOf(l: Traversal, s: T.Any) -> Maybe:  #305 (line in Coconut source)
    """
    maximumOf :: Ord a => Traversal s t a b -> s -> Maybe a
    """  #308 (line in Coconut source)
    return _coconut_tail_call(((lambda xs: Just(max(xs)) if xs else nothing)), toListOf(l, s))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOf)  #305 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def minimumOf(l: Traversal, s: T.Any) -> Maybe:  #312 (line in Coconut source)
    """
    minimumOf :: Ord a => Traversal s t a b -> s -> Maybe a
    """  #315 (line in Coconut source)
    return _coconut_tail_call(((lambda xs: Just(min(xs)) if xs else nothing)), toListOf(l, s))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOf)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def traverseOf(l: Traversal, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #319 (line in Coconut source)
    """
    traverseOf :: Applicative f => Traversal s t a b -> (a -> f b) -> s -> f t
    -- runs an effectful function on every focus: a traversal is just a
    --  traverse function
    """  #324 (line in Coconut source)
    return _coconut_tail_call(l(func), s)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseOf)  #319 (line in Coconut source)


mapMOf = traverseOf  #328 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def forOf(l: Traversal, s: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #331 (line in Coconut source)
    """
    forOf :: Applicative f => Traversal s t a b -> s -> (a -> f b) -> f t
    """  #334 (line in Coconut source)
    return _coconut_tail_call(l(func), s)  #335 (line in Coconut source)


# Operators:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(forOf)  #331 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _coconut_op_U5e_U2e(s, l: Getter) -> T.Any:  #352 (line in Coconut source)
    """
    (^.) :: s -> Getter s a -> a
    """  #355 (line in Coconut source)
    return _coconut_tail_call(view, l, s)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2e)  #352 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _coconut_op_U5e_U2e_U2e(s, l: Traversal) -> T.List[T.Any]:  #359 (line in Coconut source)
    """
    (^..) :: s -> Traversal s t a b -> [a]
    """  #362 (line in Coconut source)
    return _coconut_tail_call(toListOf, l, s)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U2e_U2e)  #359 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def _coconut_op_U5e_U3f(s, l: Traversal) -> Maybe:  #366 (line in Coconut source)
    """
    (^?) :: s -> Traversal s t a b -> Maybe a
    """  #369 (line in Coconut source)
    return _coconut_tail_call(preview, l, s)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U5e_U3f)  #366 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def _coconut_op_U25_U7e(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #373 (line in Coconut source)
    """
    (%~) :: Setter s t a b -> (a -> b) -> s -> t
    """  #376 (line in Coconut source)
    return _coconut_tail_call(_coconut_partial, over, l, func)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U25_U7e)  #373 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def _coconut_op_U2e_U7e(l: Setter, b) -> _coconut.typing.Callable[[T.Any], T.Any]:  #380 (line in Coconut source)
    """
    (.~) :: Setter s t a b -> b -> s -> t
    """  #383 (line in Coconut source)
    return _coconut_tail_call(_coconut_partial, set, l, b)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7e)  #380 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def _coconut_op_U3f_U7e(l: Setter, b) -> _coconut.typing.Callable[[T.Any], T.Any]:  #387 (line in Coconut source)
    """
    (?~) :: Setter s t a (Maybe b) -> b -> s -> t
    """  #390 (line in Coconut source)
    return _coconut_tail_call(_coconut_partial, set, l, Just(b))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3f_U7e)  #387 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def _coconut_op_U2b_U7e(l: Setter, n) -> _coconut.typing.Callable[[T.Any], T.Any]:  #394 (line in Coconut source)
    """
    (+~) :: Num a => Setter s t a a -> a -> s -> t
    """  #397 (line in Coconut source)
    return _coconut_tail_call(_coconut_partial, over, l, (_coconut_complex_partial(_coconut.operator.add, {1: n}, 2, ())))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2b_U7e)  #394 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def _coconut_op_U2d_U7e(l: Setter, n) -> _coconut.typing.Callable[[T.Any], T.Any]:  #401 (line in Coconut source)
    """
    (-~) :: Num a => Setter s t a a -> a -> s -> t
    """  #404 (line in Coconut source)
    return _coconut_tail_call(_coconut_partial, over, l, (_coconut_complex_partial(_coconut_minus, {1: n}, 2, ())))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2d_U7e)  #401 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def _coconut_op_U2a_U7e(l: Setter, n) -> _coconut.typing.Callable[[T.Any], T.Any]:  #408 (line in Coconut source)
    """
    (*~) :: Num a => Setter s t a a -> a -> s -> t
    """  #411 (line in Coconut source)
    return _coconut_tail_call(_coconut_partial, over, l, (_coconut_complex_partial(_coconut.operator.mul, {1: n}, 2, ())))  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2a_U7e)  #408 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def _coconut_op_U3c_U3e_U7e(l: Setter, x) -> _coconut.typing.Callable[[T.Any], T.Any]:  #415 (line in Coconut source)
    """
    (<>~) :: Monoid a => Setter s t a a -> a -> s -> t
    """  #418 (line in Coconut source)
    return _coconut_tail_call(_coconut_partial, over, l, _coconut_complex_partial(mappend, {1: x}, 2, ()))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U3e_U7e)  #415 (line in Coconut source)


__all__ = ["Lens", "Traversal", "Getter", "Setter", "lens", "sets", "to", "field", "makeLenses", "_1", "_2", "_3", "_4", "_5", "ix", "at", "traversed", "each", "both", "mapped", "filtered", "prism_", "_Just", "_Left", "_Right", "view", "views", "over", "set", "toListOf", "foldMapOf", "preview", "firstOf", "lastOf", "has", "lengthOf", "sumOf", "productOf", "anyOf", "allOf", "elemOf", "maximumOf", "minimumOf", "traverseOf", "mapMOf", "forOf"]  #422 (line in Coconut source)

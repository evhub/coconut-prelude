#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3fa7a951

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Monoid/Textual.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Monoid.Textual: monoids of characters, possibly with other things among them
(from the monoid-subclasses package).

A str is one, and so are a list and a Seq, whose strs of one character are the
characters, and Data.Monoid.Instances' types: ByteStringUTF8, whose bytes that aren't
UTF-8 are the other things, and the positioned types. The functions are like
Data.Text's, except that the ones that look at everything take two functions, for
what isn't a character and for what is:
    map(.upper(), "abc") == "ABC"
    map(.upper(), ["a", 1, "b"]) == ["A", 1, "B"]
    toString(repr, ["a", 1, "b"]) == "a[1]b"
    foldr((x, acc) => acc, (c, acc) => c + acc, "", ["a", 1, "b"]) == "ab"
    takeWhile(_ => True, .isalpha(), ["a", 1, "b", "2"]) == ["a", 1, "b"]
The ones with a _ at the end take only the function for characters, and foldl_ and
foldr_ skip everything else, while takeWhile_, dropWhile_, span_, and break__ (Haskell's
break_; break_ is its break) take a bool first for whether it satisfies them.

A type is one if it has __factors__ (see prelude.Data.Monoid.Internal), and
__characterPrefix__, the character that it starts with, as a Maybe, and __singleton__(c),
which makes one from a character (self is only an example of the type). __fromText__(s)
is a faster way to make one from many.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

from prelude.base.classes import asTypeOf  #27 (line in Coconut source)
from prelude.base.classes import mconcat  #27 (line in Coconut source)
from prelude.base.classes import mempty  #27 (line in Coconut source)
from prelude.base.classes import rebuild  #27 (line in Coconut source)
from prelude.base.instances import defines  #28 (line in Coconut source)
from prelude.base.instances import instance  #28 (line in Coconut source)
from prelude.base.instances import method  #28 (line in Coconut source)
from prelude.base.instances import noInstance  #28 (line in Coconut source)
from prelude.base.types import Just  #29 (line in Coconut source)
from prelude.base.types import Maybe  #29 (line in Coconut source)
from prelude.base.types import nothing  #29 (line in Coconut source)
from prelude.Data.Monoid import Internal as _Internal  #30 (line in Coconut source)
from prelude.Data.Monoid.Internal import _joined  # NOQA (it's for this module)  #31 (line in Coconut source)
from prelude.Data.Monoid.Internal import factors  # NOQA (it's for this module)  #31 (line in Coconut source)
from prelude.Data.Sequence import Seq  #32 (line in Coconut source)


# What a type has to have:


@_coconut_tco  #38 (line in Coconut source)
def _example(tp: T.Any) -> T.Any:  #38 (line in Coconut source)
    """A value of a type, or tp itself if it's a value."""  #39 (line in Coconut source)
    if (_coconut.isinstance)(tp, type):  #40 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(mempty, tp)  #40 (line in Coconut source)
    return tp  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_example)  #38 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #43 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def fromText(tp: _coconut.typing.Union[type[_coconut_typevar_M_0], _coconut_typevar_M_0], text: str) -> _coconut_typevar_M_0:  #43 (line in Coconut source)
    """
    fromText :: TextualMonoid t => Text -> t
    -- takes the type to make, or a value of that type, first
    """  #47 (line in Coconut source)
    example = _example(tp)  #48 (line in Coconut source)
    if (defines)(example, "__fromText__"):  #49 (line in Coconut source)
        return _coconut_tail_call_of(method(example, "__fromText__"))(text)  #50 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(mconcat((singleton(example, c) for c in text)), example)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromText)  #43 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #54 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def singleton(tp: _coconut.typing.Union[type[_coconut_typevar_M_1], _coconut_typevar_M_1], char: str) -> _coconut_typevar_M_1:  #54 (line in Coconut source)
    """
    singleton :: TextualMonoid t => Char -> t
    -- takes the type to make, or a value of that type, first
    """  #58 (line in Coconut source)
    example = _example(tp)  #59 (line in Coconut source)
    if (defines)(example, "__singleton__"):  #60 (line in Coconut source)
        return _coconut_tail_call_of(method(example, "__singleton__"))(char)  #61 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("TextualMonoid", tp)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #54 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def characterPrefix(t: T.Any) -> Maybe[str]:  #65 (line in Coconut source)
    """
    characterPrefix :: TextualMonoid t => t -> Maybe Char
    -- the character that something starts with, if it does start with one
    """  #69 (line in Coconut source)
    if (defines)(t, "__characterPrefix__"):  #70 (line in Coconut source)
        return _coconut_tail_call_of(method(t, "__characterPrefix__"))()  #71 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("TextualMonoid", t)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(characterPrefix)  #65 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def splitCharacterPrefix(t: _coconut_typevar_M_2) -> Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_M_2])]:  #75 (line in Coconut source)
    """
    splitCharacterPrefix :: TextualMonoid t => t -> Maybe (Char, t)
    -- the character that something starts with, and the rest
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(characterPrefix(t).__fmap__)(lambda c: (c, _Internal.drop(1, t)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitCharacterPrefix)  #75 (line in Coconut source)


@instance(str)  #83 (line in Coconut source)
class _Str(str):  #84 (line in Coconut source)
    def __singleton__(self, c: str) -> str:  #85 (line in Coconut source)
        return c  #85 (line in Coconut source)


    def __fromText__(self, text: str) -> str:  #87 (line in Coconut source)
        return text  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __characterPrefix__(self) -> Maybe[str]:  #89 (line in Coconut source)
        if self:  #89 (line in Coconut source)
            return _coconut_tail_call_of(Just)(self[0])  #89 (line in Coconut source)
        return nothing  #89 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #89 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #89 (line in Coconut source)

@instance(list, Seq)  #92 (line in Coconut source)
class _Lists(list):  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __singleton__(self, c: str) -> T.Any:  #94 (line in Coconut source)
        return _coconut_tail_call_of(rebuild)(self, [c,])  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __characterPrefix__(self) -> Maybe[str]:  #96 (line in Coconut source)
        _coconut_where_x_0 = self[0] if self else None  #98 (line in Coconut source)


        # Folds:


        if (_coconut.isinstance)(_coconut_where_x_0, str) and len(_coconut_where_x_0) == 1:  #97 (line in Coconut source)
            return _coconut_tail_call_of(Just)(_coconut_where_x_0)  #97 (line in Coconut source)
        return nothing  #97 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #98 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #98 (line in Coconut source)

_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def _either(  #104 (line in Coconut source)
    other: _coconut.typing.Callable[[_coconut_typevar_M_3], _coconut_typevar_B_0],  #105 (line in Coconut source)
    char: _coconut.typing.Callable[[str], _coconut_typevar_B_0],  #106 (line in Coconut source)
    part: _coconut_typevar_M_3) -> _coconut_typevar_B_0:  #108 (line in Coconut source)
    _coconut_case_match_to_0 = characterPrefix(part)  #108 (line in Coconut source)
    # (one function for a factor that's a character, or another for one that isn't)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
    if TYPE_CHECKING:  #110 (line in Coconut source)
        _coconut_match_set_name_c = _coconut.unmatched  #110 (line in Coconut source)
        c = _coconut.unmatched  #110 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #110 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #110 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_0[0]  #110 (line in Coconut source)
            _coconut_case_match_check_0 = True  #110 (line in Coconut source)
    if _coconut_case_match_check_0:  #110 (line in Coconut source)
        c = _coconut_match_set_name_c  #110 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
        return _coconut_tail_call_of(char)(c)  #110 (line in Coconut source)
    return _coconut_tail_call_of(other)(part)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either)  #104 (line in Coconut source)


def _characters(t: T.Any) -> T.List[str]:  #114 (line in Coconut source)
    """Only the characters."""  #115 (line in Coconut source)
    return [c for part in factors(t) for c in characterPrefix(part)]  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_characters)  #114 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #119 (line in Coconut source)
_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #119 (line in Coconut source)

def foldl(other: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_M_4], _coconut_typevar_A_0], char: _coconut.typing.Callable[[_coconut_typevar_A_0, str], _coconut_typevar_A_0], initial: _coconut_typevar_A_0, t: _coconut_typevar_M_4) -> _coconut_typevar_A_0:  #119 (line in Coconut source)
    """
    foldl :: TextualMonoid t => (a -> t -> a) -> (a -> Char -> a) -> a -> t -> a
    """  #122 (line in Coconut source)
    return reduce(  #123 (line in Coconut source)
        lambda acc, part: _either(_coconut_partial(other, acc), _coconut_partial(char, acc), part), factors(t), initial)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #119 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #128 (line in Coconut source)

def foldr(other: _coconut.typing.Callable[[_coconut_typevar_M_5, _coconut_typevar_A_1], _coconut_typevar_A_1], char: _coconut.typing.Callable[[str, _coconut_typevar_A_1], _coconut_typevar_A_1], initial: _coconut_typevar_A_1, t: _coconut_typevar_M_5) -> _coconut_typevar_A_1:  #128 (line in Coconut source)
    """
    foldr :: TextualMonoid t => (t -> a -> a) -> (Char -> a -> a) -> a -> t -> a
    """  #131 (line in Coconut source)
    return reduce(  #132 (line in Coconut source)
        lambda acc, part: _either(_coconut_complex_partial(other, {1: acc}, 2, ()), _coconut_complex_partial(char, {1: acc}, 2, ()), part),  #133 (line in Coconut source)
        reversed(factors(t)),  #134 (line in Coconut source)
        initial)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #128 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #139 (line in Coconut source)

def foldl_(char: _coconut.typing.Callable[[_coconut_typevar_A_2, str], _coconut_typevar_A_2], initial: _coconut_typevar_A_2, t: T.Any) -> _coconut_typevar_A_2:  #139 (line in Coconut source)
    """
    foldl_ :: TextualMonoid t => (a -> Char -> a) -> a -> t -> a
    -- over the characters alone
    """  #143 (line in Coconut source)
    return reduce(char, _characters(t), initial)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl_)  #139 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #147 (line in Coconut source)

def foldr_(char: _coconut.typing.Callable[[str, _coconut_typevar_A_3], _coconut_typevar_A_3], initial: _coconut_typevar_A_3, t: T.Any) -> _coconut_typevar_A_3:  #147 (line in Coconut source)
    """
    foldr_ :: TextualMonoid t => (Char -> a -> a) -> a -> t -> a
    -- over the characters alone
    """  #151 (line in Coconut source)
    return reduce(lambda acc, c: char(c, acc), reversed(_characters(t)), initial)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr_)  #147 (line in Coconut source)


_coconut_typevar_M_6 = _coconut.typing.TypeVar("_coconut_typevar_M_6", infer_variance=True)  #155 (line in Coconut source)

def toString(other: _coconut.typing.Callable[[_coconut_typevar_M_6], str], t: _coconut_typevar_M_6) -> str:  #155 (line in Coconut source)
    """
    toString :: TextualMonoid t => (t -> String) -> t -> String
    -- takes a function for whatever isn't a character
    """  #159 (line in Coconut source)
    return "".join([_either(other, ident, part) for part in factors(t)])  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toString)  #155 (line in Coconut source)


_coconut_typevar_M_7 = _coconut.typing.TypeVar("_coconut_typevar_M_7", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def toText(other: _coconut.typing.Callable[[_coconut_typevar_M_7], str], t: _coconut_typevar_M_7) -> str:  #163 (line in Coconut source)
    """
    toText :: TextualMonoid t => (t -> Text) -> t -> Text
    toText = toString
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(toString)(other, t)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toText)  #163 (line in Coconut source)


def any(pred: _coconut.typing.Callable[[str], bool], t: T.Any) -> bool:  #171 (line in Coconut source)
    """
    any :: TextualMonoid t => (Char -> Bool) -> t -> Bool
    """  #174 (line in Coconut source)
    return (isinstance)(find(pred, t), Just)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #171 (line in Coconut source)


def all(pred: _coconut.typing.Callable[[str], bool], t: T.Any) -> bool:  #178 (line in Coconut source)
    """
    all :: TextualMonoid t => (Char -> Bool) -> t -> Bool
    """  #181 (line in Coconut source)
    return not any(lambda c: not pred(c), t)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #178 (line in Coconut source)


def find(pred: _coconut.typing.Callable[[str], bool], t: T.Any) -> Maybe[str]:  #185 (line in Coconut source)
    """
    find :: TextualMonoid t => (Char -> Bool) -> t -> Maybe Char
    """  #188 (line in Coconut source)
    return next((Just(c) for c in _characters(t) if pred(c)), nothing)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #185 (line in Coconut source)


def elem(char: str, t: T.Any) -> bool:  #192 (line in Coconut source)
    """
    elem :: TextualMonoid t => Char -> t -> Bool
    """  #195 (line in Coconut source)
    return char in _characters(t)  #196 (line in Coconut source)


# Changing the characters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #192 (line in Coconut source)


_coconut_typevar_M_8 = _coconut.typing.TypeVar("_coconut_typevar_M_8", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def map(func: _coconut.typing.Callable[[str], str], t: _coconut_typevar_M_8) -> _coconut_typevar_M_8:  #202 (line in Coconut source)
    """
    map :: TextualMonoid t => (Char -> Char) -> t -> t
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(concatMap)(_coconut_base_compose(func, (_coconut_partial(singleton, t), 0, False)), t)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #202 (line in Coconut source)


_coconut_typevar_M_9 = _coconut.typing.TypeVar("_coconut_typevar_M_9", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def concatMap(func: _coconut.typing.Callable[[str], _coconut_typevar_M_9], t: _coconut_typevar_M_9) -> _coconut_typevar_M_9:  #209 (line in Coconut source)
    """
    concatMap :: TextualMonoid t => (Char -> t) -> t -> t
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(t, [_either(ident, func, part) for part in factors(t)])  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #209 (line in Coconut source)


_coconut_typevar_M_10 = _coconut.typing.TypeVar("_coconut_typevar_M_10", infer_variance=True)  #216 (line in Coconut source)

def _scanned(  #216 (line in Coconut source)
    func: _coconut.typing.Callable[[str, str], str],  #217 (line in Coconut source)
    start: _coconut.typing.Optional[str],  #218 (line in Coconut source)
    t: _coconut_typevar_M_10,  #219 (line in Coconut source)
    parts: T.List[_coconut_typevar_M_10]  #220 (line in Coconut source)
    ) -> T.List[_coconut_typevar_M_10]:  #221 (line in Coconut source)
    """
    Each part, with a character replaced by what func makes of the one before it (which is
    start, for the first, or if that's None, nothing) and itself.
    """  #225 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            acc = part = _coconut.typing.cast(_coconut.typing.Any, None)  #226 (line in Coconut source)
        else:  #232 (line in Coconut source)
            try: acc = _coconut_lambda_locals_0['acc'] if 'acc' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #232 (line in Coconut source)
            except _coconut.NameError: pass  #232 (line in Coconut source)
            try: part = _coconut_lambda_locals_0['part'] if 'part' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #232 (line in Coconut source)
            except _coconut.NameError: pass  #232 (line in Coconut source)
        def _coconut_lambda_0(c):  #232 (line in Coconut source)
            new = c if acc[1] is None else func(acc[1], c)  #232 (line in Coconut source)
            return (singleton(t, new), new)  #233 (line in Coconut source)

        return _coconut_lambda_0  #232 (line in Coconut source)
    return [  #226 (line in Coconut source)
        part  #227 (line in Coconut source)
        for part, _ in scan(  #228 (line in Coconut source)
            lambda acc, part: _either(  #229 (line in Coconut source)
                lambda other: (other, acc[1]),  #230 (line in Coconut source)
                (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #231 (line in Coconut source)
                    (lambda: (lambda: acc,  #232 (line in Coconut source)
                lambda: part, )))), part),  #235 (line in Coconut source)
            parts,  #237 (line in Coconut source)
            (mempty, start))  #238 (line in Coconut source)
        ][1:]  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scanned)  #216 (line in Coconut source)


_coconut_typevar_M_11 = _coconut.typing.TypeVar("_coconut_typevar_M_11", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #247 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[str, str], str], start: str, t: _coconut_typevar_M_11) -> _coconut_typevar_M_11:  #243 (line in Coconut source)
    """
    scanl :: TextualMonoid t => (Char -> Char -> Char) -> Char -> t -> t
    -- each character becomes the result of a left fold up to it; the start is put first
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(t, [singleton(t, start), *_scanned(func, start, t, factors(t))])  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #243 (line in Coconut source)


_coconut_typevar_M_12 = _coconut.typing.TypeVar("_coconut_typevar_M_12", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[str, str], str], t: _coconut_typevar_M_12) -> _coconut_typevar_M_12:  #251 (line in Coconut source)
    """
    scanl1 :: TextualMonoid t => (Char -> Char -> Char) -> t -> t
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(t, _scanned(func, None, t, factors(t)))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #251 (line in Coconut source)


_coconut_typevar_M_13 = _coconut.typing.TypeVar("_coconut_typevar_M_13", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[str, str], str], start: str, t: _coconut_typevar_M_13) -> _coconut_typevar_M_13:  #258 (line in Coconut source)
    """
    scanr :: TextualMonoid t => (Char -> Char -> Char) -> Char -> t -> t
    -- each character becomes the result of a right fold from it on; the start is put last
    """  #262 (line in Coconut source)
    _coconut_where_scanned_0 = _scanned(lambda acc, c: func(c, acc), start, t, factors(t)[::-1])  #264 (line in Coconut source)


    return _coconut_tail_call_of(_joined)(t, [*reversed(_coconut_where_scanned_0), singleton(t, start)])  #263 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #258 (line in Coconut source)


_coconut_typevar_M_14 = _coconut.typing.TypeVar("_coconut_typevar_M_14", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[str, str], str], t: _coconut_typevar_M_14) -> _coconut_typevar_M_14:  #267 (line in Coconut source)
    """
    scanr1 :: TextualMonoid t => (Char -> Char -> Char) -> t -> t
    """  #270 (line in Coconut source)
    _coconut_where_scanned_1 = _scanned(lambda acc, c: func(c, acc), None, t, factors(t)[::-1])  #272 (line in Coconut source)


    return _coconut_tail_call_of(_joined)(t, _coconut_where_scanned_1[::-1])  #271 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #267 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #275 (line in Coconut source)
_coconut_typevar_M_15 = _coconut.typing.TypeVar("_coconut_typevar_M_15", infer_variance=True)  #275 (line in Coconut source)

def _accumulated(  #275 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_4, str], (_coconut.typing.Tuple[_coconut_typevar_A_4, str])],  #276 (line in Coconut source)
    initial: _coconut_typevar_A_4,  #277 (line in Coconut source)
    t: _coconut_typevar_M_15,  #278 (line in Coconut source)
    parts: T.List[_coconut_typevar_M_15]) -> (  #279 (line in Coconut source)
    _coconut.typing.Tuple[_coconut_typevar_A_4, T.List[_coconut_typevar_M_15]]):  #280 (line in Coconut source)
    """The state after going through some parts, and what became of each."""  #281 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #282 (line in Coconut source)
        if TYPE_CHECKING:  #282 (line in Coconut source)
            acc = part = _coconut.typing.cast(_coconut.typing.Any, None)  #282 (line in Coconut source)
        else:  #286 (line in Coconut source)
            try: acc = _coconut_lambda_locals_1['acc'] if 'acc' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #286 (line in Coconut source)
            except _coconut.NameError: pass  #286 (line in Coconut source)
            try: part = _coconut_lambda_locals_1['part'] if 'part' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #286 (line in Coconut source)
            except _coconut.NameError: pass  #286 (line in Coconut source)
        def _coconut_lambda_1(c):  #286 (line in Coconut source)
            state, new = func(acc[0], c)  #286 (line in Coconut source)
            return (state, singleton(t, new))  #287 (line in Coconut source)

        return _coconut_lambda_1  #286 (line in Coconut source)
    states = (list)(scan(  #282 (line in Coconut source)
        lambda acc, part: _either(  #283 (line in Coconut source)
            lambda other: (acc[0], other),  #284 (line in Coconut source)
            (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #285 (line in Coconut source)
                (lambda: (lambda: acc,  #286 (line in Coconut source)
            lambda: part, )))), part),  #289 (line in Coconut source)
        parts,  #291 (line in Coconut source)
        (initial, T.cast(T.Any, None))))  #292 (line in Coconut source)
    return states[-1][0], [part for _, part in states[1:]]  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accumulated)  #275 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_M_16 = _coconut.typing.TypeVar("_coconut_typevar_M_16", infer_variance=True)  #297 (line in Coconut source)

def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_A_5, str], (_coconut.typing.Tuple[_coconut_typevar_A_5, str])], initial: _coconut_typevar_A_5, t: _coconut_typevar_M_16) -> (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_M_16]):  #297 (line in Coconut source)
    """
    mapAccumL :: TextualMonoid t => (a -> Char -> (a, Char)) -> a -> t -> (a, t)
    -- map with a state, from the start
    """  #301 (line in Coconut source)
    _coconut_where_state_0, _coconut_where_parts_0 = _accumulated(func, initial, t, factors(t))  #303 (line in Coconut source)


    return (_coconut_where_state_0, _joined(t, _coconut_where_parts_0))  #302 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #297 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #306 (line in Coconut source)
_coconut_typevar_M_17 = _coconut.typing.TypeVar("_coconut_typevar_M_17", infer_variance=True)  #306 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_A_6, str], (_coconut.typing.Tuple[_coconut_typevar_A_6, str])], initial: _coconut_typevar_A_6, t: _coconut_typevar_M_17) -> (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_M_17]):  #306 (line in Coconut source)
    """
    mapAccumR :: TextualMonoid t => (a -> Char -> (a, Char)) -> a -> t -> (a, t)
    -- map with a state, from the end
    """  #310 (line in Coconut source)
    _coconut_where_state_1, _coconut_where_parts_1 = _accumulated(func, initial, t, factors(t)[::-1])  #312 (line in Coconut source)


    # Splitting:


    return (_coconut_where_state_1, _joined(t, _coconut_where_parts_1[::-1]))  #311 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #306 (line in Coconut source)


_coconut_typevar_M_18 = _coconut.typing.TypeVar("_coconut_typevar_M_18", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def span(other: _coconut.typing.Callable[[_coconut_typevar_M_18], bool], char: _coconut.typing.Callable[[str], bool], t: _coconut_typevar_M_18) -> (_coconut.typing.Tuple[_coconut_typevar_M_18, _coconut_typevar_M_18]):  #318 (line in Coconut source)
    """
    span :: TextualMonoid t => (t -> Bool) -> (Char -> Bool) -> t -> (t, t)
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(_Internal.span)(_coconut_partial(_either, other, char), t)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #318 (line in Coconut source)


_coconut_typevar_M_19 = _coconut.typing.TypeVar("_coconut_typevar_M_19", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #328 (line in Coconut source)
def break_(other: _coconut.typing.Callable[[_coconut_typevar_M_19], bool], char: _coconut.typing.Callable[[str], bool], t: _coconut_typevar_M_19) -> (_coconut.typing.Tuple[_coconut_typevar_M_19, _coconut_typevar_M_19]):  #325 (line in Coconut source)
    """
    break :: TextualMonoid t => (t -> Bool) -> (Char -> Bool) -> t -> (t, t)
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(_Internal.break_)(_coconut_partial(_either, other, char), t)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #325 (line in Coconut source)


_coconut_typevar_M_20 = _coconut.typing.TypeVar("_coconut_typevar_M_20", infer_variance=True)  #332 (line in Coconut source)

def takeWhile(other: _coconut.typing.Callable[[_coconut_typevar_M_20], bool], char: _coconut.typing.Callable[[str], bool], t: _coconut_typevar_M_20) -> _coconut_typevar_M_20:  #332 (line in Coconut source)
    """
    takeWhile :: TextualMonoid t => (t -> Bool) -> (Char -> Bool) -> t -> t
    """  #335 (line in Coconut source)
    return span(other, char, t)[0]  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #332 (line in Coconut source)


_coconut_typevar_M_21 = _coconut.typing.TypeVar("_coconut_typevar_M_21", infer_variance=True)  #339 (line in Coconut source)

def dropWhile(other: _coconut.typing.Callable[[_coconut_typevar_M_21], bool], char: _coconut.typing.Callable[[str], bool], t: _coconut_typevar_M_21) -> _coconut_typevar_M_21:  #339 (line in Coconut source)
    """
    dropWhile :: TextualMonoid t => (t -> Bool) -> (Char -> Bool) -> t -> t
    """  #342 (line in Coconut source)
    return span(other, char, t)[1]  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #339 (line in Coconut source)


_coconut_typevar_M_22 = _coconut.typing.TypeVar("_coconut_typevar_M_22", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def span_(others: bool, char: _coconut.typing.Callable[[str], bool], t: _coconut_typevar_M_22) -> (_coconut.typing.Tuple[_coconut_typevar_M_22, _coconut_typevar_M_22]):  #346 (line in Coconut source)
    """
    span_ :: TextualMonoid t => Bool -> (Char -> Bool) -> t -> (t, t)
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(span)(lambda _: others, char, t)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span_)  #346 (line in Coconut source)


_coconut_typevar_M_23 = _coconut.typing.TypeVar("_coconut_typevar_M_23", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #356 (line in Coconut source)
def break__(others: bool, char: _coconut.typing.Callable[[str], bool], t: _coconut_typevar_M_23) -> (_coconut.typing.Tuple[_coconut_typevar_M_23, _coconut_typevar_M_23]):  #353 (line in Coconut source)
    """
    break_ :: TextualMonoid t => Bool -> (Char -> Bool) -> t -> (t, t)
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(break_)(lambda _: others, char, t)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break__)  #353 (line in Coconut source)


_coconut_typevar_M_24 = _coconut.typing.TypeVar("_coconut_typevar_M_24", infer_variance=True)  #360 (line in Coconut source)

def takeWhile_(others: bool, char: _coconut.typing.Callable[[str], bool], t: _coconut_typevar_M_24) -> _coconut_typevar_M_24:  #360 (line in Coconut source)
    """
    takeWhile_ :: TextualMonoid t => Bool -> (Char -> Bool) -> t -> t
    """  #363 (line in Coconut source)
    return span_(others, char, t)[0]  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile_)  #360 (line in Coconut source)


_coconut_typevar_M_25 = _coconut.typing.TypeVar("_coconut_typevar_M_25", infer_variance=True)  #367 (line in Coconut source)

def dropWhile_(others: bool, char: _coconut.typing.Callable[[str], bool], t: _coconut_typevar_M_25) -> _coconut_typevar_M_25:  #367 (line in Coconut source)
    """
    dropWhile_ :: TextualMonoid t => Bool -> (Char -> Bool) -> t -> t
    """  #370 (line in Coconut source)
    return span_(others, char, t)[1]  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile_)  #367 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #374 (line in Coconut source)
_coconut_typevar_M_26 = _coconut.typing.TypeVar("_coconut_typevar_M_26", infer_variance=True)  #374 (line in Coconut source)

@_coconut_tco  #383 (line in Coconut source)
def spanMaybe(  #374 (line in Coconut source)
    state: _coconut_typevar_S_0,  #375 (line in Coconut source)
    other: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_M_26], Maybe[_coconut_typevar_S_0]],  #376 (line in Coconut source)
    char: _coconut.typing.Callable[[_coconut_typevar_S_0, str], Maybe[_coconut_typevar_S_0]],  #377 (line in Coconut source)
    t: _coconut_typevar_M_26) -> (_coconut.typing.Tuple[_coconut_typevar_M_26, _coconut_typevar_M_26, _coconut_typevar_S_0]):  #378 (line in Coconut source)
    """
    spanMaybe :: TextualMonoid t => s -> (s -> t -> Maybe s) -> (s -> Char -> Maybe s) -> t -> (t, t, s)
    -- like span, with a state that each part changes, until it gives Nothing
    """  #383 (line in Coconut source)
    return _coconut_tail_call_of(_Internal.spanMaybe)(state, lambda s, part: _either(_coconut_partial(other, s), _coconut_partial(char, s), part), t)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanMaybe)  #374 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #387 (line in Coconut source)
_coconut_typevar_M_27 = _coconut.typing.TypeVar("_coconut_typevar_M_27", infer_variance=True)  #387 (line in Coconut source)

@_coconut_tco  #391 (line in Coconut source)
def spanMaybe_(state: _coconut_typevar_S_1, char: _coconut.typing.Callable[[_coconut_typevar_S_1, str], Maybe[_coconut_typevar_S_1]], t: _coconut_typevar_M_27) -> (_coconut.typing.Tuple[_coconut_typevar_M_27, _coconut_typevar_M_27, _coconut_typevar_S_1]):  #387 (line in Coconut source)
    """
    spanMaybe_ :: TextualMonoid t => s -> (s -> Char -> Maybe s) -> t -> (t, t, s)
    -- goes past anything that isn't a character
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(spanMaybe)(state, lambda s, _: Just(s), char, t)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanMaybe_)  #387 (line in Coconut source)


_coconut_typevar_M_28 = _coconut.typing.TypeVar("_coconut_typevar_M_28", infer_variance=True)  #395 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def split(pred: _coconut.typing.Callable[[str], bool], t: _coconut_typevar_M_28) -> T.List[_coconut_typevar_M_28]:  #395 (line in Coconut source)
    """
    split :: TextualMonoid t => (Char -> Bool) -> t -> [t]
    -- what's between the characters that satisfy a predicate
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(_Internal.split)(_coconut_lambda_partial(_either, lambda _: False, pred), t)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #395 (line in Coconut source)


__all__ = [  #403 (line in Coconut source)
    "fromText",  #404 (line in Coconut source)
    "singleton",  #405 (line in Coconut source)
    "splitCharacterPrefix",  #406 (line in Coconut source)
    "characterPrefix",  #407 (line in Coconut source)
    "map",  #408 (line in Coconut source)
    "concatMap",  #409 (line in Coconut source)
    "toString",  #410 (line in Coconut source)
    "toText",  #411 (line in Coconut source)
    "any",  #412 (line in Coconut source)
    "all",  #413 (line in Coconut source)
    "foldl",  #414 (line in Coconut source)
    "foldr",  #415 (line in Coconut source)
    "scanl",  #416 (line in Coconut source)
    "scanl1",  #417 (line in Coconut source)
    "scanr",  #418 (line in Coconut source)
    "scanr1",  #419 (line in Coconut source)
    "mapAccumL",  #420 (line in Coconut source)
    "mapAccumR",  #421 (line in Coconut source)
    "takeWhile",  #422 (line in Coconut source)
    "dropWhile",  #423 (line in Coconut source)
    "break_",  #424 (line in Coconut source)
    "span",  #425 (line in Coconut source)
    "spanMaybe",  #426 (line in Coconut source)
    "split",  #427 (line in Coconut source)
    "find",  #428 (line in Coconut source)
    "elem",  #429 (line in Coconut source)
    "foldl_",  #430 (line in Coconut source)
    "foldr_",  #431 (line in Coconut source)
    "takeWhile_",  #432 (line in Coconut source)
    "dropWhile_",  #433 (line in Coconut source)
    "break__",  #434 (line in Coconut source)
    "span_",  #435 (line in Coconut source)
    "spanMaybe_"]  #436 (line in Coconut source)

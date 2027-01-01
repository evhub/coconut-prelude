#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x13686190

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Text/Fuzzy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Fuzzy (the fuzzy package): finding texts that have a pattern's characters
in them, in order, as an editor's search for files does.

    simpleFilter("vm", ["vim", "emacs", "virtual machine"]) == ["vim", "virtual machine"]
    match("fnt", "infinite") == Just(Fuzzy("infinite", "infinite", 3))

Import it qualified, for the sake of its filter.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    class _coconut_data_fields_Fuzzy(_coconut.typing.Tuple['_coconut_typevar_A_0', 'str', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
        __match_args__ = ('original', 'rendered', 'score')  #16 (line in Coconut source)
        def __new__(cls, original: '_coconut_typevar_A_0', rendered: 'str', score: 'int'):  #16 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def original(self) -> '_coconut_typevar_A_0':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def rendered(self) -> 'str':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def score(self) -> 'int':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    class _coconut_data_fields_Fuzzy(_coconut.NamedTuple("Fuzzy", [("original", '_coconut_typevar_A_0'), ("rendered", 'str'), ("score", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
        __slots__ = ()  #16 (line in Coconut source)
class Fuzzy(_coconut_data_fields_Fuzzy[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
    """data Fuzzy t s = Fuzzy { original :: t, rendered :: s, score :: Int }"""  #17 (line in Coconut source)


    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('original', 'rendered', 'score')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        original: _coconut_typevar_A_0  #16 (line in Coconut source)
        rendered: str  #16 (line in Coconut source)
        score: int  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (original, rendered, score,) = _coconut.data_field_getters(3)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('original', 'rendered', 'score'))  #16 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  # type: ignore  #20 (line in Coconut source)

@_coconut_tco  #33 (line in Coconut source)
def match(pattern: str, x: _coconut_typevar_A_1, pre: str="", post: str="", extract: _coconut.typing.Callable[[_coconut_typevar_A_1], str]=ident, caseSensitive: bool=False) -> Maybe[Fuzzy[_coconut_typevar_A_1]]:  # type: ignore  #20 (line in Coconut source)
    """
    match :: TextualMonoid s => s -> t -> s -> s -> (t -> s) -> Bool -> Maybe (Fuzzy t s)
    -- the text that extract finds in x, with pre and post around each character
    --  that's in the pattern, and a score that's higher the more of them are
    --  next to each other. (Haskell's never looks at caseSensitive.)
    """  #33 (line in Coconut source)
    normal: _coconut.typing.Callable[[str], str] = ident if caseSensitive else ((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))  #34 (line in Coconut source)

    def step(  #36 (line in Coconut source)
        state: (_coconut.typing.Tuple[int, int, T.Tuple[str, ...], int]),  #37 (line in Coconut source)
        c: str) -> (  #38 (line in Coconut source)
        _coconut.typing.Tuple[int, int, T.Tuple[str, ...], int]):  #39 (line in Coconut source)
        total, run, shown, at = state  #40 (line in Coconut source)
        if at == len(pattern) or normal(pattern[at]) != normal(c):  #41 (line in Coconut source)
            return (total, 0, (*shown, c), at)  #42 (line in Coconut source)
        longer = run * 2 + 1  #43 (line in Coconut source)
        return (total + longer, longer, (*shown, pre + c + post), at + 1)  #44 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T, "str": lambda: str})  #36 (line in Coconut source)


    start: (_coconut.typing.Tuple[int, int, T.Tuple[str, ...], int]) = (0, 0, (), 0)  #46 (line in Coconut source)
    score, _, shown, found = reduce(step, extract(x), start)  #47 (line in Coconut source)
    if found == len(pattern):  #48 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Fuzzy(x, "".join(shown), score))  #48 (line in Coconut source)
    return nothing  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match)  # type: ignore  #20 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  # type: ignore  #51 (line in Coconut source)

def filter(pattern: str, xs: _coconut.typing.Iterable[_coconut_typevar_A_2], pre: str="", post: str="", extract: _coconut.typing.Callable[[_coconut_typevar_A_2], str]=ident, caseSensitive: bool=False) -> T.List[Fuzzy[_coconut_typevar_A_2]]:  # type: ignore  #51 (line in Coconut source)
    """
    filter :: TextualMonoid s => s -> [t] -> s -> s -> (t -> s) -> Bool -> [Fuzzy t s]
    -- those that match, with the highest scores first
    """  #62 (line in Coconut source)
    return sorted([  #63 (line in Coconut source)
            found.x  #65 (line in Coconut source)
            for x in xs  #66 (line in Coconut source)
            for found in [match(pattern, x, pre, post, extract, caseSensitive),] if  #67 (line in Coconut source)
            (isinstance)(found, Just)],  #68 (line in Coconut source)
        key=lambda x: -x.score)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  # type: ignore  #51 (line in Coconut source)


def simpleFilter(pattern: str, xs: _coconut.typing.Iterable[str]) -> T.List[str]:  #74 (line in Coconut source)
    """simpleFilter :: TextualMonoid s => s -> [s] -> [s]"""  #75 (line in Coconut source)
    return [x.original for x in filter(pattern, xs)]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleFilter)  #74 (line in Coconut source)


def test(pattern: str, text: str) -> bool:  #79 (line in Coconut source)
    """test :: TextualMonoid s => s -> s -> Bool -- whether they match"""  #80 (line in Coconut source)
    return match(pattern, text) != nothing  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test)  #79 (line in Coconut source)


__all__ = [  #84 (line in Coconut source)
    "Fuzzy",  #85 (line in Coconut source)
    "match",  #86 (line in Coconut source)
    "filter",  #87 (line in Coconut source)
    "simpleFilter",  #88 (line in Coconut source)
    "test"]  #89 (line in Coconut source)

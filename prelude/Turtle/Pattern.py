#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x81ff109f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Turtle/Pattern.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Turtle.Pattern (from the turtle package): patterns that text can match, like
regular expressions, but made from ordinary functions, and with results:

    match(decimal, "123") == [123]
    match(has("cat"), "concatenate") == ["cat"]
    match("can" * oneOf("nt"), "cant") == ["cant"]

    @do
    async def pair() -> Pattern[(str; int)]:
        name = await plus(letter)
        await char("=")
        return decimal |> fmap$(n => (name, n))

    match(pair(), "x=1") == [("x", 1)]

A Pattern gives every way to match, best first, so match gives a list, whose
result is empty if there's none. A str is a pattern for itself wherever one
is taken, p + q is one or the other (as p `alt` q is), and p * q is one after
the other, whose results are joined (as p <> q is).

They're backtracking parsers, which are slower than Text.Regex's for a hard
pattern; repeating one doesn't use more stack for longer texts.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)

from prelude.base.classes import Mempty  #28 (line in Coconut source)
from prelude.base.classes import Monadic  #28 (line in Coconut source)
from prelude.base.classes import asTypeOf  #28 (line in Coconut source)
from prelude.base.classes import liftA2  #28 (line in Coconut source)
from prelude.base.classes import mappend  #28 (line in Coconut source)
from prelude.base.classes import mempty  #28 (line in Coconut source)
from prelude.base.classes import pure  #28 (line in Coconut source)
from prelude.base.types import Unit  #29 (line in Coconut source)


#: a result, and where the rest of the text starts
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '(_coconut.typing.Tuple[_coconut_typevar_A_0, int])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '(_coconut.typing.Tuple[_coconut_typevar_A_0, int])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #33 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #86 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Pattern(_coconut.data_ops, _coconut.typing.Tuple['_coconut.typing.Callable[[str, int, int], _coconut.typing.Iterable[_Found[_coconut_typevar_A_1]]]', '_coconut.typing.Optional[(_coconut.typing.Callable[[str], bool])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #36 (line in Coconut source)
        __match_args__ = ('run', 'single')  #36 (line in Coconut source)
        def __new__(cls,  #36 (line in Coconut source)
            run: '_coconut.typing.Callable[[str, int, int], _coconut.typing.Iterable[_Found[_coconut_typevar_A_1]]]',  #37 (line in Coconut source)
            single: '_coconut.typing.Optional[(_coconut.typing.Callable[[str], bool])]'):  #38 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[str, int, int], _coconut.typing.Iterable[_Found[_coconut_typevar_A_1]]]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def single(self) -> '_coconut.typing.Optional[(_coconut.typing.Callable[[str], bool])]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Pattern(_coconut.NamedTuple("Pattern", [("run", '_coconut.typing.Callable[[str, int, int], _coconut.typing.Iterable[_Found[_coconut_typevar_A_1]]]'), ("single", '_coconut.typing.Optional[(_coconut.typing.Callable[[str], bool])]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Pattern(_coconut_data_fields_Pattern[_coconut_typevar_A_1],  #36 (line in Coconut source)
    Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #39 (line in Coconut source)
    """
    newtype Pattern a = Pattern {runPattern :: StateT Text [] a}
    -- run takes a text, and the positions where to start and where the text
    --  ends; single is what a pattern of a single character tests, so that
    --  repeating it is fast
    -- a Monad, MonadPlus, and Monoid
    """  #46 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('run', 'single')  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        run: _coconut.typing.Callable[[str, int, int], _coconut.typing.Iterable[_Found[_coconut_typevar_A_1]]]  #36 (line in Coconut source)
        single: _coconut.typing.Optional[(_coconut.typing.Callable[[str], bool])]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, single,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #36 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #36 (line in Coconut source)
        __iter_getitem__ = None  #36 (line in Coconut source)
    def __new__(cls,  #36 (line in Coconut source)
        run: _coconut.typing.Callable[[str, int, int], _coconut.typing.Iterable[_Found[_coconut_typevar_A_1]]],  #37 (line in Coconut source)
        single: _coconut.typing.Optional[(_coconut.typing.Callable[[str], bool])]=None):  #38 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (run, single))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #36 (line in Coconut source)
        _field_defaults = {"single": __new__.__defaults__[0]}  #36 (line in Coconut source)

    @staticmethod  #48 (line in Coconut source)
    def __pure__(x: T.Any) -> Pattern[T.Any]:  #49 (line in Coconut source)
        return Pattern(lambda _, start, _end: ((x, start),))  #49 (line in Coconut source)


    def __fmap__(  #51 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Pattern[_coconut_typevar_B_0]:  #52 (line in Coconut source)
        return Pattern(  #51 (line in Coconut source)
            lambda text, start, end: ((func(x), at) for x, at in self.run(text, start, end)))  #52 (line in Coconut source)


    def __bind__(  #55 (line in Coconut source)
        self,  #60 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_1],  #61 (line in Coconut source)
        Pattern[_coconut_typevar_B_1]]) -> Pattern[_coconut_typevar_B_1]:  #58 (line in Coconut source)
        return Pattern(lambda text, start, end: (  #58 (line in Coconut source)
            found  #59 (line in Coconut source)
            for x, at in self.run(text, start, end)  #60 (line in Coconut source)
            for found in asPattern(func(x)).run(text, at, end)))  #61 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __empty__() -> Pattern[T.Any]:  #65 (line in Coconut source)
        return Pattern(lambda _, _start, _end: ())  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def __fail__(_: str) -> Pattern[T.Any]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(Pattern.__empty__)()  #68 (line in Coconut source)


    def __alt__(  #70 (line in Coconut source)
        self, other:  #74 (line in Coconut source)
        _coconut.typing.Union[Pattern[_coconut_typevar_B_2], str]) -> Pattern[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_2]]:  #73 (line in Coconut source)
        return Pattern(lambda text, start, end: (  #73 (line in Coconut source)
            found for p in (self, other) for found in asPattern(p).run(text, start, end)))  #74 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def __mempty__() -> Pattern[T.Any]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(Pattern.__pure__)(mempty)  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __mappend__(self, other: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[T.Any]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #80 (line in Coconut source)
            mappend, self, asPattern(other))  #81 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __add__(self, other: _coconut.typing.Union[Pattern[_coconut_typevar_B_3], str]) -> Pattern[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __radd__(self,  #86 (line in Coconut source)
        other: _coconut.typing.Union[Pattern[_coconut_typevar_B_4], str]) -> Pattern[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_4]]:  #87 (line in Coconut source)
        return _coconut_tail_call_of(asPattern(  #86 (line in Coconut source)
            other  #87 (line in Coconut source)
            ).__alt__)(self)  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __mul__(  #90 (line in Coconut source)
        self,  #91 (line in Coconut source)
        other: _coconut.typing.Union[Pattern[T.Any], str]  #92 (line in Coconut source)
        ) -> Pattern[T.Any]:  #93 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __rmul__(self, other: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[T.Any]:  #95 (line in Coconut source)
        return _coconut_tail_call_of(asPattern(  #95 (line in Coconut source)
            other  #96 (line in Coconut source)
            ).__mappend__)(self)  #97 (line in Coconut source)


    def __repr__(self) -> str:  #99 (line in Coconut source)
        return "<Pattern>"  #99 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'single'))  #99 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def asPattern(p: T.Any) -> Pattern[T.Any]:  #102 (line in Coconut source)
    """
    fromString :: String -> Pattern Text
    -- also resolves placeholders like pure(x) to a Pattern
    """  #106 (line in Coconut source)
    if (_coconut.isinstance)(p, str):  #107 (line in Coconut source)
        return _coconut_tail_call_of(text)(p)  #107 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _anything)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asPattern)  #102 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #110 (line in Coconut source)

def _results(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_2], str], t: str) -> _coconut.typing.Iterable[_coconut_typevar_A_2]:  #110 (line in Coconut source)
    """All the ways to match the whole text, lazily."""  #111 (line in Coconut source)
    # (mempty is the empty text if there's nothing to tell what it is)
    return ("" if (isinstance)(x, Mempty) else x for x, at in asPattern(p).run(t, 0, len(t)) if at == len(t))  # type: ignore  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_results)  #110 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #116 (line in Coconut source)

def match_(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_3], str], t: str) -> T.List[_coconut_typevar_A_3]:  #116 (line in Coconut source)
    """
    match :: Pattern a -> Text -> [a]
    -- all the ways to match the whole text (match is a keyword in Coconut)
    """  #120 (line in Coconut source)
    return list(_results(p, t))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #116 (line in Coconut source)


def matches(p: _coconut.typing.Union[Pattern[T.Any], str], t: str) -> bool:  #124 (line in Coconut source)
    """not . null . match p -- whether the whole text matches at all"""  #125 (line in Coconut source)
    return any((True for _ in _results(p, t)))  #126 (line in Coconut source)


# Characters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matches)  #124 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Pattern[str]:  #132 (line in Coconut source)
    """satisfy :: (Char -> Bool) -> Pattern Char"""  #133 (line in Coconut source)
    return Pattern(  #134 (line in Coconut source)
        lambda t, start, end: ((t[start], start + 1),) if start < end and pred(  #135 (line in Coconut source)
            t[start]  #136 (line in Coconut source)
        ) else (),  #137 (line in Coconut source)
        pred)  #138 (line in Coconut source)


#: anyChar :: Pattern Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #132 (line in Coconut source)


anyChar: Pattern[str] = satisfy(const(True))  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)

#: dot :: Pattern Char -- anyChar
dot: Pattern[str] = anyChar  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)

_anything: Pattern[T.Any] = anyChar  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)

#: eof :: Pattern ()
eof: Pattern[Unit] = Pattern(lambda _, start, end: (((), start),) if start == end else ())  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def char(c: str) -> Pattern[str]:  #154 (line in Coconut source)
    """char :: Char -> Pattern Char"""  #155 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(_coconut_complex_partial(_coconut.operator.eq, {1: c}, 2, ()))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #154 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def notChar(c: str) -> Pattern[str]:  #159 (line in Coconut source)
    """notChar :: Char -> Pattern Char"""  #160 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(_coconut_complex_partial(_coconut.operator.ne, {1: c}, 2, ()))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notChar)  #159 (line in Coconut source)


def text(t: str) -> Pattern[str]:  #164 (line in Coconut source)
    """text :: Text -> Pattern Text"""  #165 (line in Coconut source)
    return Pattern(lambda whole, start, end:  #166 (line in Coconut source)
        ((t, start + len(t)),) if start + len(t) <= end and whole.startswith(  #167 (line in Coconut source)
            t, start  #168 (line in Coconut source)
        ) else ())  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #164 (line in Coconut source)


def _lower_ascii(t: str) -> str:  #173 (line in Coconut source)
    return "".join([c.lower() if c.isascii() else c for c in t])  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lower_ascii)  #173 (line in Coconut source)


def asciiCI(t: str) -> Pattern[str]:  #176 (line in Coconut source)
    """asciiCI :: Text -> Pattern Text -- in either case, for ASCII letters"""  #177 (line in Coconut source)
    return Pattern(lambda whole, start, end:  #178 (line in Coconut source)
        ((whole[start:start + len(t)], start + len(t)),)  #179 (line in Coconut source)
        if start + len(t) <= end and _lower_ascii(  #180 (line in Coconut source)
            whole[start:start + len(t)]  #181 (line in Coconut source)
        ) == _lower_ascii(t) else ())  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiCI)  #176 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def oneOf(cs: _coconut.typing.Iterable[str]) -> Pattern[str]:  #186 (line in Coconut source)
    """oneOf :: [Char] -> Pattern Char"""  #187 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(frozenset(cs).__contains__)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #186 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def noneOf(cs: _coconut.typing.Iterable[str]) -> Pattern[str]:  #191 (line in Coconut source)
    """noneOf :: [Char] -> Pattern Char"""  #192 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(_coconut_base_compose(frozenset(cs).__contains__, ((_coconut.operator.not_), 0, False)))  #193 (line in Coconut source)


#: space :: Pattern Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #191 (line in Coconut source)


space: Pattern[str] = satisfy(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")))  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)
#: tab :: Pattern Char
tab: Pattern[str] = char("\t")  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)
#: newline :: Pattern Char
newline: Pattern[str] = char("\n")  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)
#: crlf :: Pattern Text
crlf: Pattern[str] = text("\r\n")  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)
#: upper :: Pattern Char
upper: Pattern[str] = satisfy(((lambda _coconut_obj: _coconut_obj.isupper()) if TYPE_CHECKING else _coconut.operator.methodcaller("isupper")))  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)
#: lower :: Pattern Char
lower: Pattern[str] = satisfy(((lambda _coconut_obj: _coconut_obj.islower()) if TYPE_CHECKING else _coconut.operator.methodcaller("islower")))  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)
#: alphaNum :: Pattern Char
alphaNum: Pattern[str] = satisfy(((lambda _coconut_obj: _coconut_obj.isalnum()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalnum")))  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)
#: letter :: Pattern Char
letter: Pattern[str] = satisfy(((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")))  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)
#: digit :: Pattern Char
digit: Pattern[str] = oneOf("0123456789")  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)
#: hexDigit :: Pattern Char
hexDigit: Pattern[str] = oneOf("0123456789abcdefABCDEF")  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)
#: octDigit :: Pattern Char
octDigit: Pattern[str] = oneOf("01234567")  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)


# Repeating:
#
# What _repeated gives is a depth-first search, whose stack has, for each time
# that the pattern has been repeated, its other ways to match, and where it
# was before them. So the longest are first, and it's in constant stack space.


#: the results so far, newest first: () or (the ones before it, the last one)
if TYPE_CHECKING:  #228 (line in Coconut source)
    _Chain = _coconut.TypeAliasType("_Chain", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #228 (line in Coconut source)
else:  #228 (line in Coconut source)
    _Chain = _coconut_type_alias('_Chain', 'T.Tuple[T.Any, ...]', _coconut.globals())  #228 (line in Coconut source)



class _Level(_coconut.NamedTuple("_Level", [("ways", 'T.Iterator[_Found[T.Any]]'), ("chain", '_Chain'), ("count", 'int'), ("at", 'int')])):  #231 (line in Coconut source)
    """The other ways to match after count results, which got to at."""  #232 (line in Coconut source)


    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('ways', 'chain', 'count', 'at')  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        ways: T.Iterator[_Found[T.Any]]  #231 (line in Coconut source)
        chain: _Chain  #231 (line in Coconut source)
        count: int  #231 (line in Coconut source)
        at: int  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ways, chain, count, at,) = _coconut.data_field_getters(4)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ways', 'chain', 'count', 'at'))  #231 (line in Coconut source)

def _unchained(chain: _Chain) -> T.List[T.Any]:  #235 (line in Coconut source)
    def _coconut_lambda_0(c: _Chain):  #236 (line in Coconut source)
        return (c[1], c[0]) if c else None  #236 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_Chain": lambda: _Chain})  #236 (line in Coconut source)



    return list(unfold((_coconut_lambda_0), chain))[::-1]  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unchained)  #235 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #239 (line in Coconut source)

def _repeated(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_4], str], least: int, most: _coconut.typing.Optional[int]) -> Pattern[T.List[_coconut_typevar_A_4]]:  #239 (line in Coconut source)
    again = asPattern(p)  #240 (line in Coconut source)

    def level(t: str, end: int, chain: _Chain, count_: int, at: int) -> _Level:  #242 (line in Coconut source)
        return _Level(iter(() if count_ == most else again.run(t, at, end)), chain, count_, at)  #243 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(level, None, lambda: {"str": lambda: str, "int": lambda: int, "_Chain": lambda: _Chain, "_Level": lambda: _Level})  #242 (line in Coconut source)


    def advance(t: str, end: int, stack: T.Tuple[T.Any, ...]) -> T.Any:  #245 (line in Coconut source)
        """The next result (or None), and the stack to go on with; or None at the end."""  #246 (line in Coconut source)
        if not stack:  #247 (line in Coconut source)
            return None  #248 (line in Coconut source)
        here, below = stack  #249 (line in Coconut source)
        found = next(here.ways, None)  #250 (line in Coconut source)
        if found is None:  #251 (line in Coconut source)
            return (  #252 (line in Coconut source)
                (_unchained(here.chain), here.at) if here.count >= least else None, below)  #253 (line in Coconut source)
        x, at = found  #255 (line in Coconut source)
        # (matching nothing again and again would never end)
        if at == here.at and here.count >= least:  #257 (line in Coconut source)
            return (None, stack)  #258 (line in Coconut source)
        return (None, (level(t, end, (here.chain, x), here.count + 1, at), stack))  #259 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(advance, None, lambda: {"str": lambda: str, "int": lambda: int, "T": lambda: T})  #245 (line in Coconut source)


    return Pattern(lambda t, start, end:  #261 (line in Coconut source)
        ((filter)(_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ()),  #263 (line in Coconut source)
        unfold(_coconut_partial(advance, t, end), (level(t, end, (), 0, start), ())))))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeated)  #239 (line in Coconut source)


def _run_length(pred: _coconut.typing.Callable[[str], bool], t: str, start: int, end: int) -> int:  #267 (line in Coconut source)
    """How many characters from start on satisfy it."""  #268 (line in Coconut source)
    return next((at for at in range(start, end) if not pred(t[at])), end) - start  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_length)  #267 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def star(p: Pattern[str]) -> Pattern[str]:  #272 (line in Coconut source)
    """star :: Pattern Char -> Pattern Text -- as many as there are, or fewer"""  #273 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(p, 0)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #272 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def plus(p: Pattern[str]) -> Pattern[str]:  #277 (line in Coconut source)
    """plus :: Pattern Char -> Pattern Text -- one or more"""  #278 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(p, 1)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plus)  #277 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _joined(p: _coconut.typing.Union[Pattern[str], str], least: int) -> Pattern[str]:  #282 (line in Coconut source)
    chars_ = asPattern(p)  #283 (line in Coconut source)
    pred = chars_.single  #284 (line in Coconut source)
    if pred is None:  #285 (line in Coconut source)
        return _coconut_tail_call_of(_repeated(chars_, least, None).__fmap__)("".join)  #286 (line in Coconut source)
    return Pattern(lambda t, start, end: (  #287 (line in Coconut source)
        (t[start:start + n], start + n)  #288 (line in Coconut source)
        for n in range(_run_length(pred, t, start, end), least - 1, -1)))  #289 (line in Coconut source)


#: spaces :: Pattern Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #282 (line in Coconut source)


spaces: Pattern[str] = star(space)  #294 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #294 (line in Coconut source)
#: spaces1 :: Pattern Text
spaces1: Pattern[str] = plus(space)  #296 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #296 (line in Coconut source)

#: chars :: Pattern Text -- any text, the longest first
chars: Pattern[str] = Pattern(  #299 (line in Coconut source)
    lambda t, start, end: ((t[start:at], at) for at in range(end, start - 1, -1)))  #300 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #299 (line in Coconut source)
#: chars1 :: Pattern Text -- any text but the empty one
chars1: Pattern[str] = Pattern(  #303 (line in Coconut source)
    lambda t, start, end: ((t[start:at], at) for at in range(end, start, -1)))  #304 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #303 (line in Coconut source)

#: decimal :: Num n => Pattern n
decimal: Pattern[int] = plus(digit).__fmap__(int)  #308 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #308 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _negated(p: Pattern[T.Any]) -> Pattern[T.Any]:  #311 (line in Coconut source)
    return _coconut_tail_call_of(char("-").__bind__)(  #311 (line in Coconut source)
        lambda _: p.__fmap__((_coconut_minus)))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_negated)  #311 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def signed(p: Pattern[T.Any]) -> Pattern[T.Any]:  #316 (line in Coconut source)
    """signed :: Num a => Pattern a -> Pattern a -- after a + or -, if there's one"""  #317 (line in Coconut source)
    return _coconut_tail_call_of(char("+").__bind__(lambda _: p).__alt__(_negated(p)).__alt__)(p)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signed)  #316 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def count(n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_5], str]) -> Pattern[T.List[_coconut_typevar_A_5]]:  #321 (line in Coconut source)
    """count :: Int -> Pattern a -> Pattern [a]"""  #322 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(p, max(n, 0), max(n, 0))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #321 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def many(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_6], str]) -> Pattern[T.List[_coconut_typevar_A_6]]:  #326 (line in Coconut source)
    """many :: Pattern a -> Pattern [a]"""  #327 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(p, 0, None)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #326 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #331 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def some(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_7], str]) -> Pattern[T.List[_coconut_typevar_A_7]]:  #331 (line in Coconut source)
    """some :: Pattern a -> Pattern [a]"""  #332 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(p, 1, None)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some)  #331 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #337 (line in Coconut source)
def lowerBounded(n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_8], str]) -> Pattern[T.List[_coconut_typevar_A_8]]:  #336 (line in Coconut source)
    """lowerBounded :: Int -> Pattern a -> Pattern [a] -- at least this many"""  #337 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(p, max(n, 0), None)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerBounded)  #336 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def upperBounded(n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_9], str]) -> Pattern[T.List[_coconut_typevar_A_9]]:  #341 (line in Coconut source)
    """upperBounded :: Int -> Pattern a -> Pattern [a] -- up to this many, but at least one (if n isn't 0)"""  #342 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(p, min(max(n, 0), 1), max(n, 0))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperBounded)  #341 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def bounded(m: int, n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_10], str]) -> Pattern[T.List[_coconut_typevar_A_10]]:  #346 (line in Coconut source)
    """bounded :: Int -> Int -> Pattern a -> Pattern [a] -- from m to n of them"""  #347 (line in Coconut source)
    if m <= n:  #348 (line in Coconut source)
        return _coconut_tail_call_of(_repeated)(p, max(m, 0), max(n, 0))  #348 (line in Coconut source)
    return _coconut_tail_call_of(Pattern.__empty__)()  #348 (line in Coconut source)


# Combinators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounded)  #346 (line in Coconut source)


def invert(p: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[Unit]:  #354 (line in Coconut source)
    """invert :: Pattern a -> Pattern () -- matches the rest of the text if p doesn't"""  #355 (line in Coconut source)
    return Pattern(lambda t, start, end:  #356 (line in Coconut source)
        () if any((at == end for _, at in asPattern(p).run(t, start, end))) else (  #357 (line in Coconut source)
            ((), end),))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invert)  #354 (line in Coconut source)


def once(p: Pattern[str]) -> Pattern[str]:  #363 (line in Coconut source)
    """once :: Pattern Char -> Pattern Text"""  #364 (line in Coconut source)
    return p  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #363 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #368 (line in Coconut source)

@_coconut_tco  #369 (line in Coconut source)
def prefix(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_11], str]) -> Pattern[_coconut_typevar_A_11]:  #368 (line in Coconut source)
    """prefix :: Pattern a -> Pattern a -- at the start of the text"""  #369 (line in Coconut source)
    return _coconut_tail_call_of(asPattern(p).__bind__)(lambda x: chars.__fmap__(const(x)))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefix)  #368 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #373 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def suffix(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_12], str]) -> Pattern[_coconut_typevar_A_12]:  #373 (line in Coconut source)
    """suffix :: Pattern a -> Pattern a -- at the end of the text"""  #374 (line in Coconut source)
    return _coconut_tail_call_of(chars.__bind__)(lambda _: asPattern(p))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suffix)  #373 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def has(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_13], str]) -> Pattern[_coconut_typevar_A_13]:  #378 (line in Coconut source)
    """has :: Pattern a -> Pattern a -- anywhere in the text"""  #379 (line in Coconut source)
    return _coconut_tail_call_of(suffix)(prefix(p))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(has)  #378 (line in Coconut source)


def begins(p: _coconut.typing.Union[Pattern[str], str]) -> Pattern[str]:  #383 (line in Coconut source)
    """begins :: Pattern Text -> Pattern Text -- prefix, giving all of the text"""  #384 (line in Coconut source)
    return asPattern(p) * chars  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(begins)  #383 (line in Coconut source)


def ends(p: _coconut.typing.Union[Pattern[str], str]) -> Pattern[str]:  #388 (line in Coconut source)
    """ends :: Pattern Text -> Pattern Text"""  #389 (line in Coconut source)
    return chars * p  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ends)  #388 (line in Coconut source)


def contains(p: _coconut.typing.Union[Pattern[str], str]) -> Pattern[str]:  #393 (line in Coconut source)
    """contains :: Pattern Text -> Pattern Text"""  #394 (line in Coconut source)
    return chars * p * chars  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #393 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #398 (line in Coconut source)

def selfless(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_14], str]) -> Pattern[_coconut_typevar_A_14]:  #398 (line in Coconut source)
    """selfless :: Pattern a -> Pattern a -- the ways to match in the other order, so the shortest are first"""  #399 (line in Coconut source)
    return Pattern(lambda t, start, end: reversed(list(asPattern(p).run(t, start, end))))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selfless)  #398 (line in Coconut source)


def choice(ps: _coconut.typing.Iterable[(_coconut.typing.Union[Pattern[T.Any], str])]) -> Pattern[T.Any]:  #403 (line in Coconut source)
    """choice :: [Pattern a] -> Pattern a"""  #404 (line in Coconut source)
    _coconut_where_options_0 = list(map(asPattern, ps))  #408 (line in Coconut source)


    return Pattern(  #405 (line in Coconut source)
        lambda t, start, end: (found for p in _coconut_where_options_0 for found in p.run(t, start, end)))  #406 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #403 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #411 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def option(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_15], str]) -> Pattern[_coconut_typevar_A_15]:  #411 (line in Coconut source)
    """option :: Monoid a => Pattern a -> Pattern a -- or mempty"""  #412 (line in Coconut source)
    return _coconut_tail_call_of(asPattern(p).__alt__)(pure(mempty))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #411 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #421 (line in Coconut source)
def between(  #416 (line in Coconut source)
    open_: _coconut.typing.Union[Pattern[T.Any], str],  #417 (line in Coconut source)
    close: _coconut.typing.Union[Pattern[T.Any], str],  #418 (line in Coconut source)
    p: _coconut.typing.Union[Pattern[_coconut_typevar_A_16], str]  #419 (line in Coconut source)
    ) -> Pattern[_coconut_typevar_A_16]:  #420 (line in Coconut source)
    """between :: Pattern a -> Pattern b -> Pattern c -> Pattern c"""  #421 (line in Coconut source)
    return _coconut_tail_call_of(asPattern(open_).__bind__)(  #422 (line in Coconut source)
        lambda _: asPattern(p).__bind__(lambda x: asPattern(close).__fmap__(const(x))))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #416 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def skip(p: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[Unit]:  #427 (line in Coconut source)
    """skip :: Pattern a -> Pattern ()"""  #428 (line in Coconut source)
    return _coconut_tail_call_of(asPattern(p).__fmap__)(const(()))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip)  #427 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #432 (line in Coconut source)

def within(n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_17], str]) -> Pattern[_coconut_typevar_A_17]:  #432 (line in Coconut source)
    """within :: Int -> Pattern a -> Pattern a -- which can only look at the next n characters"""  #433 (line in Coconut source)
    return Pattern(lambda t, start, end: asPattern(p).run(t, start, min(start + max(n, 0), end)))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #432 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #437 (line in Coconut source)

def fixed(n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_18], str]) -> Pattern[_coconut_typevar_A_18]:  #437 (line in Coconut source)
    """fixed :: Int -> Pattern a -> Pattern a -- which has to match exactly the next n characters"""  #438 (line in Coconut source)
    return Pattern(lambda t, start, end: (  #439 (line in Coconut source)
        (x, at) for x, at in within(n, p).run(t, start, end) if at == start + max(n, 0)))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixed)  #437 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #444 (line in Coconut source)

@_coconut_tco  #445 (line in Coconut source)
def sepBy1(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_19], str], sep: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[T.List[_coconut_typevar_A_19]]:  #444 (line in Coconut source)
    """sepBy1 :: Pattern a -> Pattern b -> Pattern [a]"""  #445 (line in Coconut source)
    return _coconut_tail_call_of(asPattern(p).__bind__)(  #446 (line in Coconut source)
        lambda x: many(asPattern(sep).__bind__(lambda _: asPattern(p))).__fmap__(lambda xs: [x, *xs]))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #444 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #451 (line in Coconut source)

@_coconut_tco  #452 (line in Coconut source)
def sepBy(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_20], str], sep: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[T.List[_coconut_typevar_A_20]]:  #451 (line in Coconut source)
    """sepBy :: Pattern a -> Pattern b -> Pattern [a]"""  #452 (line in Coconut source)
    return _coconut_tail_call_of(sepBy1(p, sep).__alt__)(Pattern.__pure__([]))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #451 (line in Coconut source)


__all__ = [  #456 (line in Coconut source)
    "Pattern",  #457 (line in Coconut source)
    "asPattern",  #458 (line in Coconut source)
    "match_",  #459 (line in Coconut source)
    "matches",  #460 (line in Coconut source)
    "satisfy",  #461 (line in Coconut source)
    "anyChar",  #462 (line in Coconut source)
    "dot",  #463 (line in Coconut source)
    "eof",  #464 (line in Coconut source)
    "char",  #465 (line in Coconut source)
    "notChar",  #466 (line in Coconut source)
    "text",  #467 (line in Coconut source)
    "asciiCI",  #468 (line in Coconut source)
    "oneOf",  #469 (line in Coconut source)
    "noneOf",  #470 (line in Coconut source)
    "space",  #471 (line in Coconut source)
    "tab",  #472 (line in Coconut source)
    "newline",  #473 (line in Coconut source)
    "crlf",  #474 (line in Coconut source)
    "upper",  #475 (line in Coconut source)
    "lower",  #476 (line in Coconut source)
    "alphaNum",  #477 (line in Coconut source)
    "letter",  #478 (line in Coconut source)
    "digit",  #479 (line in Coconut source)
    "hexDigit",  #480 (line in Coconut source)
    "octDigit",  #481 (line in Coconut source)
    "star",  #482 (line in Coconut source)
    "plus",  #483 (line in Coconut source)
    "spaces",  #484 (line in Coconut source)
    "spaces1",  #485 (line in Coconut source)
    "chars",  #486 (line in Coconut source)
    "chars1",  #487 (line in Coconut source)
    "decimal",  #488 (line in Coconut source)
    "signed",  #489 (line in Coconut source)
    "count",  #490 (line in Coconut source)
    "many",  #491 (line in Coconut source)
    "some",  #492 (line in Coconut source)
    "lowerBounded",  #493 (line in Coconut source)
    "upperBounded",  #494 (line in Coconut source)
    "bounded",  #495 (line in Coconut source)
    "invert",  #496 (line in Coconut source)
    "once",  #497 (line in Coconut source)
    "prefix",  #498 (line in Coconut source)
    "suffix",  #499 (line in Coconut source)
    "has",  #500 (line in Coconut source)
    "begins",  #501 (line in Coconut source)
    "ends",  #502 (line in Coconut source)
    "contains",  #503 (line in Coconut source)
    "selfless",  #504 (line in Coconut source)
    "choice",  #505 (line in Coconut source)
    "option",  #506 (line in Coconut source)
    "between",  #507 (line in Coconut source)
    "skip",  #508 (line in Coconut source)
    "within",  #509 (line in Coconut source)
    "fixed",  #510 (line in Coconut source)
    "sepBy1",  #511 (line in Coconut source)
    "sepBy"]  #512 (line in Coconut source)

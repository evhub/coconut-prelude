#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb7634566

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #26 (line in Coconut source)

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
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #80 (line in Coconut source)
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
    class _coconut_data_fields_Pattern(_coconut.typing.NamedTuple("Pattern", [("run", '_coconut.typing.Callable[[str, int, int], _coconut.typing.Iterable[_Found[_coconut_typevar_A_1]]]'), ("single", '_coconut.typing.Optional[(_coconut.typing.Callable[[str], bool])]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #36 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        run: _coconut.typing.Callable[[str, int, int], _coconut.typing.Iterable[_Found[_coconut_typevar_A_1]]]  #36 (line in Coconut source)
        single: _coconut.typing.Optional[(_coconut.typing.Callable[[str], bool])]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, single,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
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
        self,  #57 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_1],  #58 (line in Coconut source)
        Pattern[_coconut_typevar_B_1]]) -> Pattern[_coconut_typevar_B_1]:  #55 (line in Coconut source)
        return Pattern(lambda text, start, end: (  #55 (line in Coconut source)
            found  #56 (line in Coconut source)
            for x, at in self.run(text, start, end)  #57 (line in Coconut source)
            for found in asPattern(func(x)).run(text, at, end)))  #58 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    def __empty__() -> Pattern[T.Any]:  #62 (line in Coconut source)
        return Pattern(lambda _, _start, _end: ())  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __fail__(_: str) -> Pattern[T.Any]:  #65 (line in Coconut source)
        return _coconut_tail_call_of(Pattern.__empty__)()  #65 (line in Coconut source)


    def __alt__(  #67 (line in Coconut source)
        self, other:  #68 (line in Coconut source)
        _coconut.typing.Union[Pattern[_coconut_typevar_B_2], str]) -> Pattern[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_2]]:  #67 (line in Coconut source)
        return Pattern(lambda text, start, end: (  #67 (line in Coconut source)
            found for p in (self, other) for found in asPattern(p).run(text, start, end)))  #68 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def __mempty__() -> Pattern[T.Any]:  #72 (line in Coconut source)
        return _coconut_tail_call_of(Pattern.__pure__)(mempty)  #72 (line in Coconut source)


    @_coconut_tco  #74 (line in Coconut source)
    def __mappend__(self, other: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[T.Any]:  #74 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #74 (line in Coconut source)
            mappend, self, asPattern(other))  #75 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __add__(self, other: _coconut.typing.Union[Pattern[_coconut_typevar_B_3], str]) -> Pattern[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #78 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __radd__(self,  #80 (line in Coconut source)
        other: _coconut.typing.Union[Pattern[_coconut_typevar_B_4], str]) -> Pattern[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_4]]:  #81 (line in Coconut source)
        return _coconut_tail_call_of(asPattern(  #80 (line in Coconut source)
            other  #81 (line in Coconut source)
            ).__alt__)(self)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __mul__(  #84 (line in Coconut source)
        self,  #85 (line in Coconut source)
        other: _coconut.typing.Union[Pattern[T.Any], str]  #86 (line in Coconut source)
        ) -> Pattern[T.Any]:  #87 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __rmul__(self, other: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[T.Any]:  #89 (line in Coconut source)
        return _coconut_tail_call_of(asPattern(  #89 (line in Coconut source)
            other  #90 (line in Coconut source)
            ).__mappend__)(self)  #91 (line in Coconut source)


    def __repr__(self) -> str:  #93 (line in Coconut source)
        return "<Pattern>"  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'single'))  #93 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def asPattern(p: T.Any) -> Pattern[T.Any]:  #96 (line in Coconut source)
    """
    fromString :: String -> Pattern Text
    -- also resolves placeholders like pure(x) to a Pattern
    """  #100 (line in Coconut source)
    if (isinstance)(p, str):  #101 (line in Coconut source)
        return _coconut_tail_call_of(text)(p)  #101 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _anything)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asPattern)  #96 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #104 (line in Coconut source)

def _results(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_2], str], t: str) -> _coconut.typing.Iterable[_coconut_typevar_A_2]:  #104 (line in Coconut source)
    """All the ways to match the whole text, lazily."""  #105 (line in Coconut source)
# (mempty is the empty text if there's nothing to tell what it is)
    return ("" if (isinstance)(x, Mempty) else x for x, at in asPattern(p).run(t, 0, len(t)) if at == len(t))  # type: ignore  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_results)  #104 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #110 (line in Coconut source)

def match_(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_3], str], t: str) -> T.List[_coconut_typevar_A_3]:  #110 (line in Coconut source)
    """
    match :: Pattern a -> Text -> [a]
    -- all the ways to match the whole text (match is a keyword in Coconut)
    """  #114 (line in Coconut source)
    return list(_results(p, t))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #110 (line in Coconut source)


def matches(p: _coconut.typing.Union[Pattern[T.Any], str], t: str) -> bool:  #118 (line in Coconut source)
    """not . null . match p -- whether the whole text matches at all"""  #119 (line in Coconut source)
    return any((True for _ in _results(p, t)))  #120 (line in Coconut source)


# Characters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matches)  #118 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Pattern[str]:  #126 (line in Coconut source)
    """satisfy :: (Char -> Bool) -> Pattern Char"""  #127 (line in Coconut source)
    return Pattern(  #128 (line in Coconut source)
        lambda t, start, end: ((t[start], start + 1),) if start < end and pred(  #129 (line in Coconut source)
            t[start]  #130 (line in Coconut source)
        ) else (),  #131 (line in Coconut source)
        pred)  #132 (line in Coconut source)


#: anyChar :: Pattern Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #126 (line in Coconut source)


anyChar: Pattern[str] = satisfy(const(True))  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)

#: dot :: Pattern Char -- anyChar
dot: Pattern[str] = anyChar  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)

_anything: Pattern[T.Any] = anyChar  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)

#: eof :: Pattern ()
eof: Pattern[Unit] = Pattern(lambda _, start, end: (((), start),) if start == end else ())  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def char(c: str) -> Pattern[str]:  #148 (line in Coconut source)
    """char :: Char -> Pattern Char"""  #149 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(_coconut_complex_partial(_coconut.operator.eq, {1: c}, 2, ()))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #148 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def notChar(c: str) -> Pattern[str]:  #153 (line in Coconut source)
    """notChar :: Char -> Pattern Char"""  #154 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(_coconut_complex_partial(_coconut.operator.ne, {1: c}, 2, ()))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notChar)  #153 (line in Coconut source)


def text(t: str) -> Pattern[str]:  #158 (line in Coconut source)
    """text :: Text -> Pattern Text"""  #159 (line in Coconut source)
    return Pattern(lambda whole, start, end:  #160 (line in Coconut source)
        ((t, start + len(t)),) if start + len(t) <= end and whole.startswith(  #161 (line in Coconut source)
            t, start  #162 (line in Coconut source)
        ) else ())  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #158 (line in Coconut source)


def _lower_ascii(t: str) -> str:  #167 (line in Coconut source)
    return "".join((c.lower() if c.isascii() else c for c in t))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lower_ascii)  #167 (line in Coconut source)


def asciiCI(t: str) -> Pattern[str]:  #170 (line in Coconut source)
    """asciiCI :: Text -> Pattern Text -- in either case, for ASCII letters"""  #171 (line in Coconut source)
    return Pattern(lambda whole, start, end:  #172 (line in Coconut source)
        ((whole[start:start + len(t)], start + len(t)),)  #173 (line in Coconut source)
        if start + len(t) <= end and _lower_ascii(  #174 (line in Coconut source)
            whole[start:start + len(t)]  #175 (line in Coconut source)
        ) == _lower_ascii(t) else ())  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiCI)  #170 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def oneOf(cs: _coconut.typing.Iterable[str]) -> Pattern[str]:  #180 (line in Coconut source)
    """oneOf :: [Char] -> Pattern Char"""  #181 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(frozenset(cs).__contains__)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #180 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def noneOf(cs: _coconut.typing.Iterable[str]) -> Pattern[str]:  #185 (line in Coconut source)
    """noneOf :: [Char] -> Pattern Char"""  #186 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(_coconut_base_compose(frozenset(cs).__contains__, ((_coconut.operator.not_), 0, False)))  #187 (line in Coconut source)


#: space :: Pattern Char
if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #185 (line in Coconut source)


space: Pattern[str] = satisfy(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")))  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)
#: tab :: Pattern Char
tab: Pattern[str] = char("\t")  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)
#: newline :: Pattern Char
newline: Pattern[str] = char("\n")  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)
#: crlf :: Pattern Text
crlf: Pattern[str] = text("\r\n")  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)
#: upper :: Pattern Char
upper: Pattern[str] = satisfy(((lambda _coconut_obj: _coconut_obj.isupper()) if TYPE_CHECKING else _coconut.operator.methodcaller("isupper")))  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)
#: lower :: Pattern Char
lower: Pattern[str] = satisfy(((lambda _coconut_obj: _coconut_obj.islower()) if TYPE_CHECKING else _coconut.operator.methodcaller("islower")))  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)
#: alphaNum :: Pattern Char
alphaNum: Pattern[str] = satisfy(((lambda _coconut_obj: _coconut_obj.isalnum()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalnum")))  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)
#: letter :: Pattern Char
letter: Pattern[str] = satisfy(((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha")))  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)
#: digit :: Pattern Char
digit: Pattern[str] = oneOf("0123456789")  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)
#: hexDigit :: Pattern Char
hexDigit: Pattern[str] = oneOf("0123456789abcdefABCDEF")  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)
#: octDigit :: Pattern Char
octDigit: Pattern[str] = oneOf("01234567")  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)


# Repeating:
#
# What _repeated gives is a depth-first search, whose stack has, for each time
# that the pattern has been repeated, its other ways to match, and where it
# was before them. So the longest are first, and it's in constant stack space.


#: the results so far, newest first: () or (the ones before it, the last one)
if TYPE_CHECKING:  #222 (line in Coconut source)
    _Chain = _coconut.TypeAliasType("_Chain", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    _Chain = _coconut_type_alias('_Chain', 'T.Tuple[T.Any, ...]', _coconut.globals())  #222 (line in Coconut source)



class _Level(_coconut.typing.NamedTuple("_Level", [("ways", 'T.Iterator[_Found[T.Any]]'), ("chain", '_Chain'), ("count", 'int'), ("at", 'int')])):  #225 (line in Coconut source)
    """The other ways to match after count results, which got to at."""  #226 (line in Coconut source)


    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ('ways', 'chain', 'count', 'at')  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        ways: T.Iterator[_Found[T.Any]]  #225 (line in Coconut source)
        chain: _Chain  #225 (line in Coconut source)
        count: int  #225 (line in Coconut source)
        at: int  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ways, chain, count, at,) = _coconut.data_field_getters(4)  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ways', 'chain', 'count', 'at'))  #225 (line in Coconut source)

def _unchained(chain: _Chain) -> T.List[T.Any]:  #229 (line in Coconut source)
    def _coconut_lambda_0(c: _Chain):  #230 (line in Coconut source)
        return (c[1], c[0]) if c else None  #230 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_Chain": lambda: _Chain})  #230 (line in Coconut source)



    return list(unfold((_coconut_lambda_0), chain))[::-1]  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unchained)  #229 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #233 (line in Coconut source)

def _repeated(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_4], str], least: int, most: _coconut.typing.Optional[int]) -> Pattern[T.List[_coconut_typevar_A_4]]:  #233 (line in Coconut source)
    again = asPattern(p)  #234 (line in Coconut source)

    def level(t: str, end: int, chain: _Chain, count_: int, at: int) -> _Level:  #236 (line in Coconut source)
        return _Level(iter(() if count_ == most else again.run(t, at, end)), chain, count_, at)  #237 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(level, None, lambda: {"str": lambda: str, "int": lambda: int, "_Chain": lambda: _Chain, "_Level": lambda: _Level})  #236 (line in Coconut source)


    def advance(t: str, end: int, stack: T.Tuple[T.Any, ...]) -> T.Any:  #239 (line in Coconut source)
        """The next result (or None), and the stack to go on with; or None at the end."""  #240 (line in Coconut source)
        if not stack:  #241 (line in Coconut source)
            return None  #242 (line in Coconut source)
        here, below = stack  #243 (line in Coconut source)
        found = next(here.ways, None)  #244 (line in Coconut source)
        if found is None:  #245 (line in Coconut source)
            return (  #246 (line in Coconut source)
                (_unchained(here.chain), here.at) if here.count >= least else None, below)  #247 (line in Coconut source)
        x, at = found  #249 (line in Coconut source)
# (matching nothing again and again would never end)
        if at == here.at and here.count >= least:  #251 (line in Coconut source)
            return (None, stack)  #252 (line in Coconut source)
        return (None, (level(t, end, (here.chain, x), here.count + 1, at), stack))  #253 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(advance, None, lambda: {"str": lambda: str, "int": lambda: int, "T": lambda: T})  #239 (line in Coconut source)


    return Pattern(lambda t, start, end:  #255 (line in Coconut source)
        ((filter)(_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ()),  #257 (line in Coconut source)
        unfold(_coconut_partial(advance, t, end), (level(t, end, (), 0, start), ())))))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_repeated)  #233 (line in Coconut source)


def _run_length(pred: _coconut.typing.Callable[[str], bool], t: str, start: int, end: int) -> int:  #261 (line in Coconut source)
    """How many characters from start on satisfy it."""  #262 (line in Coconut source)
    return next((at for at in range(start, end) if not pred(t[at])), end) - start  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_length)  #261 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def star(p: Pattern[str]) -> Pattern[str]:  #266 (line in Coconut source)
    """star :: Pattern Char -> Pattern Text -- as many as there are, or fewer"""  #267 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(p, 0)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(star)  #266 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def plus(p: Pattern[str]) -> Pattern[str]:  #271 (line in Coconut source)
    """plus :: Pattern Char -> Pattern Text -- one or more"""  #272 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(p, 1)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plus)  #271 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _joined(p: _coconut.typing.Union[Pattern[str], str], least: int) -> Pattern[str]:  #276 (line in Coconut source)
    chars_ = asPattern(p)  #277 (line in Coconut source)
    pred = chars_.single  #278 (line in Coconut source)
    if pred is None:  #279 (line in Coconut source)
        return _coconut_tail_call_of(_repeated(chars_, least, None).__fmap__)("".join)  #280 (line in Coconut source)
    return Pattern(lambda t, start, end: (  #281 (line in Coconut source)
        (t[start:start + n], start + n)  #282 (line in Coconut source)
        for n in range(_run_length(pred, t, start, end), least - 1, -1)))  #283 (line in Coconut source)


#: spaces :: Pattern Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #276 (line in Coconut source)


spaces: Pattern[str] = star(space)  #288 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #288 (line in Coconut source)
#: spaces1 :: Pattern Text
spaces1: Pattern[str] = plus(space)  #290 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #290 (line in Coconut source)

#: chars :: Pattern Text -- any text, the longest first
chars: Pattern[str] = Pattern(  #293 (line in Coconut source)
    lambda t, start, end: ((t[start:at], at) for at in range(end, start - 1, -1)))  #294 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #293 (line in Coconut source)
#: chars1 :: Pattern Text -- any text but the empty one
chars1: Pattern[str] = Pattern(  #297 (line in Coconut source)
    lambda t, start, end: ((t[start:at], at) for at in range(end, start, -1)))  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #297 (line in Coconut source)

#: decimal :: Num n => Pattern n
decimal: Pattern[int] = plus(digit).__fmap__(int)  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _negated(p: Pattern[T.Any]) -> Pattern[T.Any]:  #305 (line in Coconut source)
    return _coconut_tail_call_of(char("-").__bind__)(  #305 (line in Coconut source)
        lambda _: p.__fmap__((_coconut_minus)))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_negated)  #305 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def signed(p: Pattern[T.Any]) -> Pattern[T.Any]:  #310 (line in Coconut source)
    """signed :: Num a => Pattern a -> Pattern a -- after a + or -, if there's one"""  #311 (line in Coconut source)
    return _coconut_tail_call_of(char("+").__bind__(lambda _: p).__alt__(_negated(p)).__alt__)(p)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signed)  #310 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #315 (line in Coconut source)
def count(n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_5], str]) -> Pattern[T.List[_coconut_typevar_A_5]]:  #315 (line in Coconut source)
    """count :: Int -> Pattern a -> Pattern [a]"""  #316 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(p, max(n, 0), max(n, 0))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #315 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #320 (line in Coconut source)
def many(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_6], str]) -> Pattern[T.List[_coconut_typevar_A_6]]:  #320 (line in Coconut source)
    """many :: Pattern a -> Pattern [a]"""  #321 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(p, 0, None)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #320 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def some(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_7], str]) -> Pattern[T.List[_coconut_typevar_A_7]]:  #325 (line in Coconut source)
    """some :: Pattern a -> Pattern [a]"""  #326 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(p, 1, None)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(some)  #325 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #330 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def lowerBounded(n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_8], str]) -> Pattern[T.List[_coconut_typevar_A_8]]:  #330 (line in Coconut source)
    """lowerBounded :: Int -> Pattern a -> Pattern [a] -- at least this many"""  #331 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(p, max(n, 0), None)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerBounded)  #330 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def upperBounded(n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_9], str]) -> Pattern[T.List[_coconut_typevar_A_9]]:  #335 (line in Coconut source)
    """upperBounded :: Int -> Pattern a -> Pattern [a] -- up to this many, but at least one (if n isn't 0)"""  #336 (line in Coconut source)
    return _coconut_tail_call_of(_repeated)(p, min(max(n, 0), 1), max(n, 0))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperBounded)  #335 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #340 (line in Coconut source)
def bounded(m: int, n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_10], str]) -> Pattern[T.List[_coconut_typevar_A_10]]:  #340 (line in Coconut source)
    """bounded :: Int -> Int -> Pattern a -> Pattern [a] -- from m to n of them"""  #341 (line in Coconut source)
    if m <= n:  #342 (line in Coconut source)
        return _coconut_tail_call_of(_repeated)(p, max(m, 0), max(n, 0))  #342 (line in Coconut source)
    return _coconut_tail_call_of(Pattern.__empty__)()  #342 (line in Coconut source)


# Combinators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounded)  #340 (line in Coconut source)


def invert(p: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[Unit]:  #348 (line in Coconut source)
    """invert :: Pattern a -> Pattern () -- matches the rest of the text if p doesn't"""  #349 (line in Coconut source)
    return Pattern(lambda t, start, end:  #350 (line in Coconut source)
        () if any((at == end for _, at in asPattern(p).run(t, start, end))) else (  #351 (line in Coconut source)
            ((), end),))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invert)  #348 (line in Coconut source)


def once(p: Pattern[str]) -> Pattern[str]:  #357 (line in Coconut source)
    """once :: Pattern Char -> Pattern Text"""  #358 (line in Coconut source)
    return p  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #357 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #362 (line in Coconut source)

@_coconut_tco  #362 (line in Coconut source)
def prefix(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_11], str]) -> Pattern[_coconut_typevar_A_11]:  #362 (line in Coconut source)
    """prefix :: Pattern a -> Pattern a -- at the start of the text"""  #363 (line in Coconut source)
    return _coconut_tail_call_of(asPattern(p).__bind__)(lambda x: chars.__fmap__(const(x)))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefix)  #362 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #367 (line in Coconut source)

@_coconut_tco  #367 (line in Coconut source)
def suffix(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_12], str]) -> Pattern[_coconut_typevar_A_12]:  #367 (line in Coconut source)
    """suffix :: Pattern a -> Pattern a -- at the end of the text"""  #368 (line in Coconut source)
    return _coconut_tail_call_of(chars.__bind__)(lambda _: asPattern(p))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suffix)  #367 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #372 (line in Coconut source)

@_coconut_tco  #372 (line in Coconut source)
def has(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_13], str]) -> Pattern[_coconut_typevar_A_13]:  #372 (line in Coconut source)
    """has :: Pattern a -> Pattern a -- anywhere in the text"""  #373 (line in Coconut source)
    return _coconut_tail_call_of(suffix)(prefix(p))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(has)  #372 (line in Coconut source)


def begins(p: _coconut.typing.Union[Pattern[str], str]) -> Pattern[str]:  #377 (line in Coconut source)
    """begins :: Pattern Text -> Pattern Text -- prefix, giving all of the text"""  #378 (line in Coconut source)
    return asPattern(p) * chars  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(begins)  #377 (line in Coconut source)


def ends(p: _coconut.typing.Union[Pattern[str], str]) -> Pattern[str]:  #382 (line in Coconut source)
    """ends :: Pattern Text -> Pattern Text"""  #383 (line in Coconut source)
    return chars * p  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ends)  #382 (line in Coconut source)


def contains(p: _coconut.typing.Union[Pattern[str], str]) -> Pattern[str]:  #387 (line in Coconut source)
    """contains :: Pattern Text -> Pattern Text"""  #388 (line in Coconut source)
    return chars * p * chars  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contains)  #387 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #392 (line in Coconut source)

def selfless(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_14], str]) -> Pattern[_coconut_typevar_A_14]:  #392 (line in Coconut source)
    """selfless :: Pattern a -> Pattern a -- the ways to match in the other order, so the shortest are first"""  #393 (line in Coconut source)
    return Pattern(lambda t, start, end: reversed(list(asPattern(p).run(t, start, end))))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selfless)  #392 (line in Coconut source)


def choice(ps: _coconut.typing.Iterable[(_coconut.typing.Union[Pattern[T.Any], str])]) -> Pattern[T.Any]:  #397 (line in Coconut source)
    """choice :: [Pattern a] -> Pattern a"""  #398 (line in Coconut source)
    _coconut_where_options_0 = list(map(asPattern, ps))  #400 (line in Coconut source)


    return Pattern(lambda t, start, end: (found for p in _coconut_where_options_0 for found in p.run(t, start, end)))  #399 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #397 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #403 (line in Coconut source)

@_coconut_tco  #403 (line in Coconut source)
def option(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_15], str]) -> Pattern[_coconut_typevar_A_15]:  #403 (line in Coconut source)
    """option :: Monoid a => Pattern a -> Pattern a -- or mempty"""  #404 (line in Coconut source)
    return _coconut_tail_call_of(asPattern(p).__alt__)(pure(mempty))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #403 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #408 (line in Coconut source)

@_coconut_tco  #408 (line in Coconut source)
def between(  #408 (line in Coconut source)
    open_: _coconut.typing.Union[Pattern[T.Any], str],  #409 (line in Coconut source)
    close: _coconut.typing.Union[Pattern[T.Any], str],  #410 (line in Coconut source)
    p: _coconut.typing.Union[Pattern[_coconut_typevar_A_16], str]  #411 (line in Coconut source)
    ) -> Pattern[_coconut_typevar_A_16]:  #412 (line in Coconut source)
    """between :: Pattern a -> Pattern b -> Pattern c -> Pattern c"""  #413 (line in Coconut source)
    return _coconut_tail_call_of(asPattern(open_).__bind__)(  #414 (line in Coconut source)
        lambda _: asPattern(p).__bind__(lambda x: asPattern(close).__fmap__(const(x))))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #408 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def skip(p: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[Unit]:  #419 (line in Coconut source)
    """skip :: Pattern a -> Pattern ()"""  #420 (line in Coconut source)
    return _coconut_tail_call_of(asPattern(p).__fmap__)(const(()))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skip)  #419 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #424 (line in Coconut source)

def within(n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_17], str]) -> Pattern[_coconut_typevar_A_17]:  #424 (line in Coconut source)
    """within :: Int -> Pattern a -> Pattern a -- which can only look at the next n characters"""  #425 (line in Coconut source)
    return Pattern(lambda t, start, end: asPattern(p).run(t, start, min(start + max(n, 0), end)))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #424 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #429 (line in Coconut source)

def fixed(n: int, p: _coconut.typing.Union[Pattern[_coconut_typevar_A_18], str]) -> Pattern[_coconut_typevar_A_18]:  #429 (line in Coconut source)
    """fixed :: Int -> Pattern a -> Pattern a -- which has to match exactly the next n characters"""  #430 (line in Coconut source)
    return Pattern(lambda t, start, end: (  #431 (line in Coconut source)
        (x, at) for x, at in within(n, p).run(t, start, end) if at == start + max(n, 0)))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixed)  #429 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #436 (line in Coconut source)

@_coconut_tco  #436 (line in Coconut source)
def sepBy1(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_19], str], sep: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[T.List[_coconut_typevar_A_19]]:  #436 (line in Coconut source)
    """sepBy1 :: Pattern a -> Pattern b -> Pattern [a]"""  #437 (line in Coconut source)
    return _coconut_tail_call_of(asPattern(p).__bind__)(  #438 (line in Coconut source)
        lambda x: many(asPattern(sep).__bind__(lambda _: asPattern(p))).__fmap__(lambda xs: [x, *xs]))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #436 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #443 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def sepBy(p: _coconut.typing.Union[Pattern[_coconut_typevar_A_20], str], sep: _coconut.typing.Union[Pattern[T.Any], str]) -> Pattern[T.List[_coconut_typevar_A_20]]:  #443 (line in Coconut source)
    """sepBy :: Pattern a -> Pattern b -> Pattern [a]"""  #444 (line in Coconut source)
    return _coconut_tail_call_of(sepBy1(p, sep).__alt__)(Pattern.__pure__([]))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #443 (line in Coconut source)


__all__ = [  #448 (line in Coconut source)
    "Pattern",  #449 (line in Coconut source)
    "asPattern",  #450 (line in Coconut source)
    "match_",  #451 (line in Coconut source)
    "matches",  #452 (line in Coconut source)
    "satisfy",  #453 (line in Coconut source)
    "anyChar",  #454 (line in Coconut source)
    "dot",  #455 (line in Coconut source)
    "eof",  #456 (line in Coconut source)
    "char",  #457 (line in Coconut source)
    "notChar",  #458 (line in Coconut source)
    "text",  #459 (line in Coconut source)
    "asciiCI",  #460 (line in Coconut source)
    "oneOf",  #461 (line in Coconut source)
    "noneOf",  #462 (line in Coconut source)
    "space",  #463 (line in Coconut source)
    "tab",  #464 (line in Coconut source)
    "newline",  #465 (line in Coconut source)
    "crlf",  #466 (line in Coconut source)
    "upper",  #467 (line in Coconut source)
    "lower",  #468 (line in Coconut source)
    "alphaNum",  #469 (line in Coconut source)
    "letter",  #470 (line in Coconut source)
    "digit",  #471 (line in Coconut source)
    "hexDigit",  #472 (line in Coconut source)
    "octDigit",  #473 (line in Coconut source)
    "star",  #474 (line in Coconut source)
    "plus",  #475 (line in Coconut source)
    "spaces",  #476 (line in Coconut source)
    "spaces1",  #477 (line in Coconut source)
    "chars",  #478 (line in Coconut source)
    "chars1",  #479 (line in Coconut source)
    "decimal",  #480 (line in Coconut source)
    "signed",  #481 (line in Coconut source)
    "count",  #482 (line in Coconut source)
    "many",  #483 (line in Coconut source)
    "some",  #484 (line in Coconut source)
    "lowerBounded",  #485 (line in Coconut source)
    "upperBounded",  #486 (line in Coconut source)
    "bounded",  #487 (line in Coconut source)
    "invert",  #488 (line in Coconut source)
    "once",  #489 (line in Coconut source)
    "prefix",  #490 (line in Coconut source)
    "suffix",  #491 (line in Coconut source)
    "has",  #492 (line in Coconut source)
    "begins",  #493 (line in Coconut source)
    "ends",  #494 (line in Coconut source)
    "contains",  #495 (line in Coconut source)
    "selfless",  #496 (line in Coconut source)
    "choice",  #497 (line in Coconut source)
    "option",  #498 (line in Coconut source)
    "between",  #499 (line in Coconut source)
    "skip",  #500 (line in Coconut source)
    "within",  #501 (line in Coconut source)
    "fixed",  #502 (line in Coconut source)
    "sepBy1",  #503 (line in Coconut source)
    "sepBy"]  #504 (line in Coconut source)

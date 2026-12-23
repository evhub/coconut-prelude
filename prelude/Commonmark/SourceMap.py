#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc20c57d5

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Commonmark/SourceMap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.SourceMap: where each kind of thing starts and ends in the source,
for highlighting it:
    runWithSourceMap(commonmark(withSourceMap(Html), "input", text).x)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
import functools as _functools  #8 (line in Coconut source)

from prelude.base.classes import mappend  #10 (line in Coconut source)
from prelude.base.foldable import sequence  #11 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Commonmark.Tokens import SourcePos  #14 (line in Coconut source)
from prelude.Commonmark.Types import Attributes  #15 (line in Coconut source)
from prelude.Commonmark.Types import ListSpacing  #15 (line in Coconut source)
from prelude.Commonmark.Types import ListType  #15 (line in Coconut source)
from prelude.Commonmark.Types import SourceRange  #15 (line in Coconut source)
from prelude.Commonmark.Types import noContent  #15 (line in Coconut source)
from prelude.Commonmark.Types import toPlainText  #15 (line in Coconut source)
from prelude.Control.Monad.State import State  #16 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #16 (line in Coconut source)
from prelude.Control.Monad.State import modify  #16 (line in Coconut source)
from prelude.Control.Monad.State import runState  #16 (line in Coconut source)
from prelude.Control.Monad.State import state  #16 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    _Names = _coconut.TypeAliasType("_Names", 'T.Tuple[str, ...]')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _Names = _coconut_type_alias('_Names', 'T.Tuple[str, ...]', _coconut.globals())  #19 (line in Coconut source)



def _joined(a: (_coconut.typing.Tuple[_Names, _Names]), b: (_coconut.typing.Tuple[_Names, _Names])) -> (_coconut.typing.Tuple[_Names, _Names]):  #22 (line in Coconut source)
    return (a[0] + b[0], a[1] + b[1])  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #22 (line in Coconut source)


class SourceMap(_coconut.typing.NamedTuple("SourceMap", [("unSourceMap", 'frozendict[SourcePos, (_coconut.typing.Tuple[_Names, _Names])]')])):  #25 (line in Coconut source)
    """
    newtype SourceMap = SourceMap { unSourceMap :: Map SourcePos (Seq Text, Seq Text) }
    -- the names of what starts at each position, with the outermost first, and
    --  of what ends there, with the outermost last
    """  #30 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('unSourceMap',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        unSourceMap: frozendict[SourcePos, (_coconut.typing.Tuple[_Names, _Names])]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSourceMap,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    def __new__(cls, unSourceMap: frozendict[SourcePos, (_coconut.typing.Tuple[_Names, _Names])]=frozendict()):  #25 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unSourceMap,))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #25 (line in Coconut source)
        _field_defaults = {"unSourceMap": __new__.__defaults__[0]}  #25 (line in Coconut source)

    def __mappend__(self, other: SourceMap) -> SourceMap:  #32 (line in Coconut source)
        return SourceMap(self.unSourceMap | {  #33 (line in Coconut source)
            pos: _joined(self.unSourceMap.get(pos, ((), ())), names) for pos, names in other.unSourceMap.items()})  #34 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __mempty__() -> SourceMap:  #38 (line in Coconut source)
        return SourceMap()  #38 (line in Coconut source)


# The state is the name of what was made last, which `ranged` says the place
#  of, and the map so far:

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSourceMap',))  #38 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    _State = _coconut.TypeAliasType("_State", '(_coconut.typing.Tuple[_coconut.typing.Optional[str], SourceMap])')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _State = _coconut_type_alias('_State', '(_coconut.typing.Tuple[_coconut.typing.Optional[str], SourceMap])', _coconut.globals())  #43 (line in Coconut source)



@_coconut_tco  #46 (line in Coconut source)
def _constant(x: T.Any) -> State[_State, T.Any]:  #46 (line in Coconut source)
    return _coconut_tail_call_of(state)(lambda st: (x, st))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constant)  #46 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def _list_of(actions: T.List[WithSourceMap]) -> State[_State, T.List[T.Any]]:  #49 (line in Coconut source)
    if actions:  #50 (line in Coconut source)
        return _coconut_tail_call_of(sequence)([x.unWithSourceMap for x in actions])  #50 (line in Coconut source)
    return _coconut_tail_call_of(_constant)([])  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_of)  #49 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _made(name: str, dunder: str) -> T.Any:  #53 (line in Coconut source)
    """A class method that makes something, from nothing that's made of other things."""  #54 (line in Coconut source)
    return _coconut_tail_call_of(T.cast(T.Any, classmethod))(lambda cls, *args: cls(_constant(method(cls._inner, dunder)(*args)))._named(name))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #53 (line in Coconut source)


def _around(name: str, dunder: str) -> T.Any:  #58 (line in Coconut source)
    """A method that makes something out of this."""  #59 (line in Coconut source)
    return lambda self, *args: type(self)(self.unWithSourceMap.__fmap__(lambda x: method(x, dunder)(*args)))._named(name)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #58 (line in Coconut source)


class WithSourceMap():  #63 (line in Coconut source)
    """
    newtype WithSourceMap a = WithSourceMap { unWithSourceMap :: State (Maybe Text, SourceMap) a }
    -- something, and a State that collects where its parts are. The types to
    --  parse to are its subclasses: withSourceMap(Html), and so on
    """  #68 (line in Coconut source)
    _inner: T.Any = None  #69 (line in Coconut source)

    def __init__(self, action: State[_State, T.Any]) -> None:  #71 (line in Coconut source)
        self.unWithSourceMap = action  # NOQA (this is where it's defined)  #72 (line in Coconut source)


    def __repr__(self) -> str:  #74 (line in Coconut source)
        return repr(evalState(self.unWithSourceMap, (None, SourceMap())))  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def _named(self, name: str) -> WithSourceMap:  #76 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(self.unWithSourceMap.__bind__(lambda x: addName(name).__fmap__(const(x))))  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __mappend__(self, other: WithSourceMap) -> WithSourceMap:  #79 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(self.unWithSourceMap.__bind__(lambda x: other.unWithSourceMap.__fmap__(lambda y: mappend(x, y))))  #80 (line in Coconut source)


    @classmethod  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def __mempty__(cls) -> WithSourceMap:  #83 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_constant(noContent(cls._inner)))  #83 (line in Coconut source)


    def __addAttributes__(self, _attributes: Attributes) -> WithSourceMap:  #85 (line in Coconut source)
        return self  #85 (line in Coconut source)


    @_coconut_tco  #87 (line in Coconut source)
    def __toPlainText__(self) -> str:  #87 (line in Coconut source)
        return _coconut_tail_call_of(toPlainText)(evalState(self.unWithSourceMap, (None, SourceMap())))  #87 (line in Coconut source)


    @classmethod  #89 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def __ranged__(cls, positions: SourceRange, x: WithSourceMap) -> WithSourceMap:  #90 (line in Coconut source)
        def added(st: _State) -> _State:  #91 (line in Coconut source)
            name, found = st  #92 (line in Coconut source)
            if name is None:  #93 (line in Coconut source)
                return st  #94 (line in Coconut source)
            starts = {start: ((name,), ()) for start, _ in positions.unSourceRange}  #95 (line in Coconut source)
            ends = {end: ((), (name,)) for _, end in positions.unSourceRange}  #96 (line in Coconut source)
# (what's outside of something comes after it here)
            return (None, mappend(mappend(SourceMap(frozendict(starts)), found), SourceMap(frozendict(ends))))  #98 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(added, None, lambda: {"_State": lambda: _State})  #91 (line in Coconut source)


        return _coconut_tail_call_of(cls)(x.unWithSourceMap.__bind__(lambda y: modify(added).__fmap__(const(y))))  #100 (line in Coconut source)


    __lineBreak__ = _made("lineBreak", "__lineBreak__")  #102 (line in Coconut source)
    __softBreak__ = _made("softBreak", "__softBreak__")  #103 (line in Coconut source)
    __inlineText__ = _made("str", "__inlineText__")  #104 (line in Coconut source)
    __entity__ = _made("str", "__entity__")  #105 (line in Coconut source)
    __escapedChar__ = _made("escapedChar", "__escapedChar__")  #106 (line in Coconut source)
    __code__ = _made("code", "__code__")  #107 (line in Coconut source)
    __rawInline__ = _made("rawInline", "__rawInline__")  #108 (line in Coconut source)
    __emph__ = _around("emph", "__emph__")  #109 (line in Coconut source)
    __strong__ = _around("strong", "__strong__")  #110 (line in Coconut source)
    __link__ = _around("link", "__link__")  #111 (line in Coconut source)
    __image__ = _around("image", "__image__")  #112 (line in Coconut source)

    @classmethod  #114 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def _of_inlines(cls, name: str, dunder: str, inlines: WithSourceMap, *args: T.Any) -> WithSourceMap:  #115 (line in Coconut source)
        return _coconut_tail_call_of(cls(inlines.unWithSourceMap.__fmap__(lambda x: method(cls._inner, dunder)(*args, x)))._named)(name)  #116 (line in Coconut source)


    @classmethod  #118 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def __paragraph__(cls, inlines: WithSourceMap) -> WithSourceMap:  #119 (line in Coconut source)
        return _coconut_tail_call_of(cls._of_inlines)("paragraph", "__paragraph__", inlines)  #120 (line in Coconut source)


    @classmethod  #122 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def __plain__(cls, inlines: WithSourceMap) -> WithSourceMap:  #123 (line in Coconut source)
        return _coconut_tail_call_of(cls._of_inlines)("plain", "__plain__", inlines)  #123 (line in Coconut source)


    @classmethod  #125 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def __heading__(cls, level: int, inlines: WithSourceMap) -> WithSourceMap:  #126 (line in Coconut source)
        return _coconut_tail_call_of(cls._of_inlines)(f"heading{level}", "__heading__", inlines, level)  #127 (line in Coconut source)


    __thematicBreak__ = _made("thematicBreak", "__thematicBreak__")  #129 (line in Coconut source)
    __blockQuote__ = _around("blockQuote", "__blockQuote__")  #130 (line in Coconut source)
    __codeBlock__ = _made("codeBlock", "__codeBlock__")  #131 (line in Coconut source)
    __rawBlock__ = _made("rawBlock", "__rawBlock__")  #132 (line in Coconut source)
    __referenceLinkDefinition__ = _made("referenceLinkDefinition", "__referenceLinkDefinition__")  #133 (line in Coconut source)

    @classmethod  #135 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def __listOf__(cls, listType: ListType, spacing: ListSpacing, items: T.List[WithSourceMap]) -> WithSourceMap:  #136 (line in Coconut source)
        return _coconut_tail_call_of(cls(_list_of(items).__fmap__(_coconut_partial(method(cls._inner, "__listOf__"), listType, spacing)))._named)("list")  #137 (line in Coconut source)

# What the extensions have:


    __singleQuoted__ = _around("singleQuoted", "__singleQuoted__")  #141 (line in Coconut source)
    __doubleQuoted__ = _around("doubleQuoted", "__doubleQuoted__")  #142 (line in Coconut source)
    __strikethrough__ = _around("strikethrough", "__strikethrough__")  #143 (line in Coconut source)
    __superscript__ = _around("superscript", "__superscript__")  #144 (line in Coconut source)
    __subscript__ = _around("subscript", "__subscript__")  #145 (line in Coconut source)
    __inlineMath__ = _made("inlineMath", "__inlineMath__")  #146 (line in Coconut source)
    __displayMath__ = _made("displayMath", "__displayMath__")  #147 (line in Coconut source)
    __emoji__ = _made("emoji", "__emoji__")  #148 (line in Coconut source)
    __wikilink__ = _around("wikilink", "__wikilink__")  #149 (line in Coconut source)
    __alert__ = _around("alert", "__alert__")  #150 (line in Coconut source)
    __div___ = _around("div", "__div___")  #151 (line in Coconut source)
    __spanWith__ = _around("span", "__spanWith__")  #152 (line in Coconut source)
    __footnote__ = _around("footnote", "__footnote__")  #153 (line in Coconut source)
    __footnoteRef__ = _around("footnoteRef", "__footnoteRef__")  #154 (line in Coconut source)

    @classmethod  #156 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def __footnoteList__(cls, notes: T.List[WithSourceMap]) -> WithSourceMap:  #157 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_list_of(notes).__fmap__(method(cls._inner, "__footnoteList__")))  #158 (line in Coconut source)


    @classmethod  #160 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def __taskList__(  #161 (line in Coconut source)
        cls, listType: ListType, spacing: ListSpacing, items: T.List[(_coconut.typing.Tuple[bool, WithSourceMap])]  #162 (line in Coconut source)
        ) -> WithSourceMap:  #163 (line in Coconut source)
        return _coconut_tail_call_of(cls(_list_of([item for _, item in items]).__fmap__(lambda xs: (  #164 (line in Coconut source)
            method(cls._inner, "__taskList__")(listType, spacing, [(checked, x) for (checked, _), x in zip(items, xs)])  #165 (line in Coconut source)
            )))._named)("taskList")  #166 (line in Coconut source)


    @classmethod  #168 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def __definitionList__(  #169 (line in Coconut source)
        cls, spacing: ListSpacing, items: T.List[(_coconut.typing.Tuple[WithSourceMap, T.List[WithSourceMap]])]  #170 (line in Coconut source)
        ) -> WithSourceMap:  #171 (line in Coconut source)
        return _coconut_tail_call_of(cls(_list_of([term for term, _ in items]).__bind__(lambda terms: (  #172 (line in Coconut source)
            _table_of([definitions for _, definitions in items]).__fmap__(  #173 (line in Coconut source)
                lambda found: method(cls._inner, "__definitionList__")(spacing, list(zip(terms, found))))  #174 (line in Coconut source)
            )))._named)("definitionList")  #176 (line in Coconut source)


    @classmethod  #178 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    def __pipeTable__(  #179 (line in Coconut source)
        cls, alignments: T.Any, headers: T.List[WithSourceMap], rows: T.List[T.List[WithSourceMap]]  #180 (line in Coconut source)
        ) -> WithSourceMap:  #181 (line in Coconut source)
        return _coconut_tail_call_of(cls(_list_of(headers).__bind__(lambda cells: (  #182 (line in Coconut source)
            _table_of(rows).__fmap__(_coconut_partial(method(cls._inner, "__pipeTable__"), alignments, cells))  #183 (line in Coconut source)
            )))._named)("pipeTable")  #184 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #182 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def _table_of(rows: T.List[T.List[WithSourceMap]]) -> State[_State, T.List[T.List[T.Any]]]:  #187 (line in Coconut source)
    if rows:  #188 (line in Coconut source)
        return _coconut_tail_call_of(sequence)(list(map(_list_of, rows)))  #188 (line in Coconut source)
    return _coconut_tail_call_of(_constant)([])  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_of)  #187 (line in Coconut source)


@_functools.lru_cache(maxsize=None)  #191 (line in Coconut source)
@_coconut_tco  #192 (line in Coconut source)
def withSourceMap(tp: type) -> type[WithSourceMap]:  #192 (line in Coconut source)
    """
    withSourceMap(Html) is the type to parse to for what is WithSourceMap (Html a)
    in Haskell.
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(T.cast)(T.Any, type("WithSourceMap", (WithSourceMap,), {"_inner": tp}))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSourceMap)  #191 (line in Coconut source)


def runWithSourceMap(x: WithSourceMap) -> (_coconut.typing.Tuple[T.Any, SourceMap]):  #200 (line in Coconut source)
    """
    runWithSourceMap :: (Show a, Monoid a) => WithSourceMap a -> (a, SourceMap)
    """  #203 (line in Coconut source)
    _coconut_where_result_0, (_coconut_where___0, _coconut_where_found_0) = runState(x.unWithSourceMap, (None, SourceMap()))  #205 (line in Coconut source)


    return (_coconut_where_result_0, _coconut_where_found_0)  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWithSourceMap)  #200 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def addName(name: str) -> State[_State, Unit]:  #208 (line in Coconut source)
    """
    addName :: Text -> WithSourceMap ()
    -- (a State here) says what was just made, for an instance of a class of
    --  your own
    """  #213 (line in Coconut source)
    if TYPE_CHECKING:  #214 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((name, found)) for [_coconut_wildcard, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #214 (line in Coconut source)
    else:  #214 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #214 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
            _coconut_match_check_0 = False  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #214 (line in Coconut source)
                found = _coconut_sentinel  #214 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
            if _coconut_match_args_len == 1:  #214 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #214 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #214 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_0[1]  #214 (line in Coconut source)
                    if not _coconut_match_kwargs:  #214 (line in Coconut source)
                        _coconut_match_check_0 = True  #214 (line in Coconut source)
            if _coconut_match_check_0:  #214 (line in Coconut source)
                found = _coconut_match_set_name_found  #214 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #214 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'modify(def ((_, found)) => (name, found))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)
            if _coconut_match_check_0 is False:  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('modify(def ((_, found)) => (name, found))', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
            return (name, found)  #214 (line in Coconut source)

    return _coconut_tail_call_of(modify)(((lambda _coconut_lambda_arg_0: ([((name, found)) for [_coconut_wildcard, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addName)  #208 (line in Coconut source)


__all__ = [  #217 (line in Coconut source)
    "SourceMap",  #218 (line in Coconut source)
    "WithSourceMap",  #219 (line in Coconut source)
    "withSourceMap",  #220 (line in Coconut source)
    "runWithSourceMap",  #221 (line in Coconut source)
    "addName"]  #222 (line in Coconut source)

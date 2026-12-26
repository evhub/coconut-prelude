#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5712aa46

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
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
from prelude.Control.Monad.State import State  #23 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #23 (line in Coconut source)
from prelude.Control.Monad.State import modify  #23 (line in Coconut source)
from prelude.Control.Monad.State import runState  #23 (line in Coconut source)
from prelude.Control.Monad.State import state  #23 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    _Names = _coconut.TypeAliasType("_Names", 'T.Tuple[str, ...]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _Names = _coconut_type_alias('_Names', 'T.Tuple[str, ...]', _coconut.globals())  #26 (line in Coconut source)



def _joined(  #29 (line in Coconut source)
    a: (_coconut.typing.Tuple[_Names, _Names]),  #30 (line in Coconut source)
    b: (_coconut.typing.Tuple[_Names, _Names])) -> (  #31 (line in Coconut source)
    _coconut.typing.Tuple[_Names, _Names]):  #32 (line in Coconut source)
    return (a[0] + b[0], a[1] + b[1])  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #29 (line in Coconut source)


class SourceMap(_coconut.NamedTuple("SourceMap", [("unSourceMap", 'frozendict[SourcePos, (_coconut.typing.Tuple[_Names, _Names])]')])):  #35 (line in Coconut source)
    """
    newtype SourceMap = SourceMap { unSourceMap :: Map SourcePos (Seq Text, Seq Text) }
    -- the names of what starts at each position, with the outermost first, and
    --  of what ends there, with the outermost last
    """  #40 (line in Coconut source)

    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('unSourceMap',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        unSourceMap: frozendict[SourcePos, (_coconut.typing.Tuple[_Names, _Names])]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSourceMap,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    def __new__(cls, unSourceMap: frozendict[SourcePos, (_coconut.typing.Tuple[_Names, _Names])]=frozendict()):  #35 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unSourceMap,))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #35 (line in Coconut source)
        _field_defaults = {"unSourceMap": __new__.__defaults__[0]}  #35 (line in Coconut source)

    def __mappend__(self, other: SourceMap) -> SourceMap:  #42 (line in Coconut source)
        return SourceMap(self.unSourceMap | {  #43 (line in Coconut source)
            pos: _joined(self.unSourceMap.get(pos, ((), ())), names)  #44 (line in Coconut source)
            for pos, names in other.unSourceMap.items()})  #45 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __mempty__() -> SourceMap:  #49 (line in Coconut source)
        return SourceMap()  #49 (line in Coconut source)


    # The state is the name of what was made last, which `ranged` says the place
    #  of, and the map so far:

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSourceMap',))  #49 (line in Coconut source)

if TYPE_CHECKING:  #54 (line in Coconut source)
    _State = _coconut.TypeAliasType("_State", '(_coconut.typing.Tuple[_coconut.typing.Optional[str], SourceMap])')  # type: _coconut.typing.TypeAlias  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    _State = _coconut_type_alias('_State', '(_coconut.typing.Tuple[_coconut.typing.Optional[str], SourceMap])', _coconut.globals())  #54 (line in Coconut source)



@_coconut_tco  #57 (line in Coconut source)
def _constant(x: T.Any) -> State[_State, T.Any]:  #57 (line in Coconut source)
    return _coconut_tail_call_of(state)(lambda st: (x, st))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constant)  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _list_of(actions: T.List[WithSourceMap]) -> State[_State, T.List[T.Any]]:  #60 (line in Coconut source)
    if actions:  #61 (line in Coconut source)
        return _coconut_tail_call_of(sequence)([x.unWithSourceMap for x in actions])  #61 (line in Coconut source)
    return _coconut_tail_call_of(_constant)([])  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_of)  #60 (line in Coconut source)


def _made(name: str, dunder: str) -> T.Any:  #64 (line in Coconut source)
    """A class method that makes something, from nothing that's made of other things."""  #65 (line in Coconut source)
    return T.cast(T.Any, classmethod)(  #66 (line in Coconut source)
        lambda cls, *args: cls(_constant(method(cls._inner, dunder)(*args)))._named(name))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #64 (line in Coconut source)


def _around(name: str, dunder: str) -> T.Any:  #71 (line in Coconut source)
    """A method that makes something out of this."""  #72 (line in Coconut source)
    return lambda self, *args: type(self)(  #73 (line in Coconut source)
        self.unWithSourceMap.__fmap__(lambda x: method(x, dunder)(*args))  #74 (line in Coconut source)
        )._named(name)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_around)  #71 (line in Coconut source)


class WithSourceMap():  #78 (line in Coconut source)
    """
    newtype WithSourceMap a = WithSourceMap { unWithSourceMap :: State (Maybe Text, SourceMap) a }
    -- something, and a State that collects where its parts are. The types to
    --  parse to are its subclasses: withSourceMap(Html), and so on
    """  #83 (line in Coconut source)
    _inner: T.Any = None  #84 (line in Coconut source)

    def __init__(self, action: State[_State, T.Any]) -> None:  #86 (line in Coconut source)
        self.unWithSourceMap = action  # NOQA (this is where it's defined)  #87 (line in Coconut source)


    def __repr__(self) -> str:  #89 (line in Coconut source)
        return repr(  #89 (line in Coconut source)
            evalState(self.unWithSourceMap, (None, SourceMap())))  #90 (line in Coconut source)


    @_coconut_tco  #93 (line in Coconut source)
    def _named(self, name: str) -> WithSourceMap:  #93 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(self.unWithSourceMap.__bind__(lambda x: addName(name).__fmap__(const(x))))  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __mappend__(self, other: WithSourceMap) -> WithSourceMap:  #96 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(  #97 (line in Coconut source)
            self.unWithSourceMap.__bind__(  #98 (line in Coconut source)
                lambda x: other.unWithSourceMap.__fmap__(lambda y: mappend(x, y))))  #99 (line in Coconut source)


    @classmethod  #103 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def __mempty__(cls) -> WithSourceMap:  #104 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_constant(noContent(cls._inner)))  #104 (line in Coconut source)


    def __addAttributes__(self, _attributes: Attributes) -> WithSourceMap:  #106 (line in Coconut source)
        return self  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __toPlainText__(self) -> str:  #108 (line in Coconut source)
        return _coconut_tail_call_of(toPlainText)(  #108 (line in Coconut source)
            evalState(self.unWithSourceMap, (None, SourceMap())))  #109 (line in Coconut source)


    @classmethod  #112 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def __ranged__(cls, positions: SourceRange, x: WithSourceMap) -> WithSourceMap:  #113 (line in Coconut source)
        def added(st: _State) -> _State:  #114 (line in Coconut source)
            name, found = st  #115 (line in Coconut source)
            if name is None:  #116 (line in Coconut source)
                return st  #117 (line in Coconut source)
            starts = {start: ((name,), ()) for start, _ in positions.unSourceRange}  #118 (line in Coconut source)
            ends = {end: ((), (name,)) for _, end in positions.unSourceRange}  #119 (line in Coconut source)
            # (what's outside of something comes after it here)
            return (  #121 (line in Coconut source)
                None,  #122 (line in Coconut source)
                mappend(  #123 (line in Coconut source)
                    mappend(SourceMap(frozendict(starts)), found),  #124 (line in Coconut source)
                    SourceMap(frozendict(ends))))  #125 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(added, None, lambda: {"_State": lambda: _State})  #114 (line in Coconut source)


        return _coconut_tail_call_of(cls)(x.unWithSourceMap.__bind__(lambda y: modify(added).__fmap__(const(y))))  #129 (line in Coconut source)


    __lineBreak__ = _made("lineBreak", "__lineBreak__")  #131 (line in Coconut source)
    __softBreak__ = _made("softBreak", "__softBreak__")  #132 (line in Coconut source)
    __inlineText__ = _made("str", "__inlineText__")  #133 (line in Coconut source)
    __entity__ = _made("str", "__entity__")  #134 (line in Coconut source)
    __escapedChar__ = _made("escapedChar", "__escapedChar__")  #135 (line in Coconut source)
    __code__ = _made("code", "__code__")  #136 (line in Coconut source)
    __rawInline__ = _made("rawInline", "__rawInline__")  #137 (line in Coconut source)
    __emph__ = _around("emph", "__emph__")  #138 (line in Coconut source)
    __strong__ = _around("strong", "__strong__")  #139 (line in Coconut source)
    __link__ = _around("link", "__link__")  #140 (line in Coconut source)
    __image__ = _around("image", "__image__")  #141 (line in Coconut source)

    @classmethod  #143 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def _of_inlines(  #144 (line in Coconut source)
        cls,  #145 (line in Coconut source)
        name: str,  #146 (line in Coconut source)
        dunder: str,  #147 (line in Coconut source)
        inlines: WithSourceMap,  #148 (line in Coconut source)
        *args: T.Any  #149 (line in Coconut source)
        ) -> WithSourceMap:  #150 (line in Coconut source)
        return _coconut_tail_call_of(cls(  #151 (line in Coconut source)
            inlines.unWithSourceMap.__fmap__(lambda x: method(cls._inner, dunder)(*args, x))  #152 (line in Coconut source)
            )._named)(name)  #153 (line in Coconut source)


    @classmethod  #155 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def __paragraph__(cls, inlines: WithSourceMap) -> WithSourceMap:  #156 (line in Coconut source)
        return _coconut_tail_call_of(cls._of_inlines)("paragraph", "__paragraph__", inlines)  #157 (line in Coconut source)


    @classmethod  #159 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def __plain__(cls, inlines: WithSourceMap) -> WithSourceMap:  #160 (line in Coconut source)
        return _coconut_tail_call_of(cls._of_inlines)(  #160 (line in Coconut source)
            "plain", "__plain__", inlines)  #161 (line in Coconut source)


    @classmethod  #164 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def __heading__(cls, level: int, inlines: WithSourceMap) -> WithSourceMap:  #165 (line in Coconut source)
        return _coconut_tail_call_of(cls._of_inlines)(f"heading{level}", "__heading__", inlines, level)  #166 (line in Coconut source)


    __thematicBreak__ = _made("thematicBreak", "__thematicBreak__")  #168 (line in Coconut source)
    __blockQuote__ = _around("blockQuote", "__blockQuote__")  #169 (line in Coconut source)
    __codeBlock__ = _made("codeBlock", "__codeBlock__")  #170 (line in Coconut source)
    __rawBlock__ = _made("rawBlock", "__rawBlock__")  #171 (line in Coconut source)
    __referenceLinkDefinition__ = _made(  #172 (line in Coconut source)
        "referenceLinkDefinition", "__referenceLinkDefinition__")  #173 (line in Coconut source)

    @classmethod  #176 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def __listOf__(  #177 (line in Coconut source)
        cls,  #178 (line in Coconut source)
        listType: ListType,  #179 (line in Coconut source)
        spacing: ListSpacing,  #180 (line in Coconut source)
        items: T.List[WithSourceMap]  #181 (line in Coconut source)
        ) -> WithSourceMap:  #182 (line in Coconut source)
        return _coconut_tail_call_of(cls(  #183 (line in Coconut source)
            _list_of(items).__fmap__(  #184 (line in Coconut source)
                _coconut_partial(method(cls._inner, "__listOf__"), listType, spacing))  #185 (line in Coconut source)
            )._named)("list")  #187 (line in Coconut source)

    # What the extensions have:


    __singleQuoted__ = _around("singleQuoted", "__singleQuoted__")  #191 (line in Coconut source)
    __doubleQuoted__ = _around("doubleQuoted", "__doubleQuoted__")  #192 (line in Coconut source)
    __strikethrough__ = _around("strikethrough", "__strikethrough__")  #193 (line in Coconut source)
    __superscript__ = _around("superscript", "__superscript__")  #194 (line in Coconut source)
    __subscript__ = _around("subscript", "__subscript__")  #195 (line in Coconut source)
    __inlineMath__ = _made("inlineMath", "__inlineMath__")  #196 (line in Coconut source)
    __displayMath__ = _made("displayMath", "__displayMath__")  #197 (line in Coconut source)
    __emoji__ = _made("emoji", "__emoji__")  #198 (line in Coconut source)
    __wikilink__ = _around("wikilink", "__wikilink__")  #199 (line in Coconut source)
    __alert__ = _around("alert", "__alert__")  #200 (line in Coconut source)
    __div___ = _around("div", "__div___")  #201 (line in Coconut source)
    __spanWith__ = _around("span", "__spanWith__")  #202 (line in Coconut source)
    __footnote__ = _around("footnote", "__footnote__")  #203 (line in Coconut source)
    __footnoteRef__ = _around("footnoteRef", "__footnoteRef__")  #204 (line in Coconut source)

    @classmethod  #206 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def __footnoteList__(cls, notes: T.List[WithSourceMap]) -> WithSourceMap:  #207 (line in Coconut source)
        return _coconut_tail_call_of(cls)(_list_of(notes).__fmap__(method(cls._inner, "__footnoteList__")))  #208 (line in Coconut source)


    @classmethod  #210 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def __taskList__(  #211 (line in Coconut source)
        cls,  #212 (line in Coconut source)
        listType: ListType,  #213 (line in Coconut source)
        spacing: ListSpacing,  #214 (line in Coconut source)
        items: T.List[(_coconut.typing.Tuple[bool, WithSourceMap])]  #215 (line in Coconut source)
        ) -> WithSourceMap:  #216 (line in Coconut source)
        return _coconut_tail_call_of(cls(_list_of([item for _, item in items]).__fmap__(lambda xs: (  #217 (line in Coconut source)
            method(cls._inner, "__taskList__")(  #218 (line in Coconut source)
                listType, spacing, [(checked, x) for (checked, _), x in zip(items, xs)])  #219 (line in Coconut source)
            )))._named)("taskList")  #221 (line in Coconut source)


    @classmethod  #223 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def __definitionList__(  #224 (line in Coconut source)
        cls,  #225 (line in Coconut source)
        spacing: ListSpacing,  #226 (line in Coconut source)
        items: T.List[(_coconut.typing.Tuple[WithSourceMap, T.List[WithSourceMap]])]  #227 (line in Coconut source)
        ) -> WithSourceMap:  #228 (line in Coconut source)
        return _coconut_tail_call_of(cls(_list_of([term for term, _ in items]).__bind__(lambda terms: (  #229 (line in Coconut source)
            _table_of([definitions for _, definitions in items]).__fmap__(  #230 (line in Coconut source)
                lambda found: method(cls._inner, "__definitionList__")(  #231 (line in Coconut source)
                    spacing, list(zip(terms, found))))  #232 (line in Coconut source)
            )))._named)("definitionList")  #235 (line in Coconut source)


    @classmethod  #237 (line in Coconut source)
    @_coconut_tco  #238 (line in Coconut source)
    def __pipeTable__(  #238 (line in Coconut source)
        cls,  #239 (line in Coconut source)
        alignments: T.Any,  #240 (line in Coconut source)
        headers: T.List[WithSourceMap],  #241 (line in Coconut source)
        rows: T.List[T.List[WithSourceMap]]  #242 (line in Coconut source)
        ) -> WithSourceMap:  #243 (line in Coconut source)
        return _coconut_tail_call_of(cls(_list_of(headers).__bind__(lambda cells: (  #244 (line in Coconut source)
            _table_of(rows).__fmap__(  #245 (line in Coconut source)
                _coconut_partial(method(cls._inner, "__pipeTable__"), alignments, cells))  #246 (line in Coconut source)
            )))._named)("pipeTable")  #248 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #244 (line in Coconut source)

@_coconut_tco  #251 (line in Coconut source)
def _table_of(  #251 (line in Coconut source)
    rows: T.List[T.List[WithSourceMap]]  #252 (line in Coconut source)
    ) -> State[_State, T.List[T.List[T.Any]]]:  #253 (line in Coconut source)
    if rows:  #254 (line in Coconut source)
        return _coconut_tail_call_of(sequence)(list(map(_list_of, rows)))  #254 (line in Coconut source)
    return _coconut_tail_call_of(_constant)([])  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_of)  #251 (line in Coconut source)


@_functools.lru_cache(maxsize=None)  #257 (line in Coconut source)
def withSourceMap(tp: type) -> type[WithSourceMap]:  #258 (line in Coconut source)
    """
    withSourceMap(Html) is the type to parse to for what is WithSourceMap (Html a)
    in Haskell.
    """  #262 (line in Coconut source)
    return T.cast(T.Any, type("WithSourceMap", (WithSourceMap,), {"_inner": tp}))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSourceMap)  #257 (line in Coconut source)


def runWithSourceMap(x: WithSourceMap) -> (_coconut.typing.Tuple[T.Any, SourceMap]):  #266 (line in Coconut source)
    """
    runWithSourceMap :: (Show a, Monoid a) => WithSourceMap a -> (a, SourceMap)
    """  #269 (line in Coconut source)
    _coconut_where_result_0, (_coconut_where___0, _coconut_where_found_0) = runState(x.unWithSourceMap, (None, SourceMap()))  #271 (line in Coconut source)


    return (_coconut_where_result_0, _coconut_where_found_0)  #270 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWithSourceMap)  #266 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def addName(name: str) -> State[_State, Unit]:  #274 (line in Coconut source)
    """
    addName :: Text -> WithSourceMap ()
    -- (a State here) says what was just made, for an instance of a class of
    --  your own
    """  #279 (line in Coconut source)
    if TYPE_CHECKING:  #280 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((name, found)) for [_coconut_wildcard, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #280 (line in Coconut source)
    else:  #280 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #280 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #280 (line in Coconut source)
                found = _coconut_sentinel  #280 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #280 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #280 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, found))', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #280 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #280 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, found))', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_0[1]  #280 (line in Coconut source)
            if _coconut_match_kwargs:  #280 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, found))', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)
            found = _coconut_match_set_name_found  #280 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #280 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, found))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #280 (line in Coconut source)
            return (name, found)  #280 (line in Coconut source)

    return _coconut_tail_call_of(modify)(((lambda _coconut_lambda_arg_0: ([((name, found)) for [_coconut_wildcard, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addName)  #274 (line in Coconut source)


__all__ = [  #283 (line in Coconut source)
    "SourceMap",  #284 (line in Coconut source)
    "WithSourceMap",  #285 (line in Coconut source)
    "withSourceMap",  #286 (line in Coconut source)
    "runWithSourceMap",  #287 (line in Coconut source)
    "addName"]  #288 (line in Coconut source)

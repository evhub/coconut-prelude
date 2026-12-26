#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xab14cd3a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Render.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Render (from the clay package): styles as text.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import putStr  #7 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.Clay import Stylesheet as _S  #9 (line in Coconut source)
from prelude.Clay.Common import browsers  #10 (line in Coconut source)
from prelude.Clay.Property import cssNumberText  #11 (line in Coconut source)
from prelude.Clay.Property import plain  #11 (line in Coconut source)
from prelude.Clay.Property import Prefix  #11 (line in Coconut source)
from prelude.Clay.Property import Prefixed  #11 (line in Coconut source)
from prelude.Clay.Selector import Adjacent  #12 (line in Coconut source)
from prelude.Clay.Selector import Attr  #12 (line in Coconut source)
from prelude.Clay.Selector import AttrBegins  #12 (line in Coconut source)
from prelude.Clay.Selector import AttrContains  #12 (line in Coconut source)
from prelude.Clay.Selector import AttrEnds  #12 (line in Coconut source)
from prelude.Clay.Selector import AttrHyph  #12 (line in Coconut source)
from prelude.Clay.Selector import AttrSpace  #12 (line in Coconut source)
from prelude.Clay.Selector import AttrVal  #12 (line in Coconut source)
from prelude.Clay.Selector import Child  #12 (line in Coconut source)
from prelude.Clay.Selector import Class  #12 (line in Coconut source)
from prelude.Clay.Selector import Combined  #12 (line in Coconut source)
from prelude.Clay.Selector import Deep  #12 (line in Coconut source)
from prelude.Clay.Selector import Elem  #12 (line in Coconut source)
from prelude.Clay.Selector import Id  #12 (line in Coconut source)
from prelude.Clay.Selector import Predicate  #12 (line in Coconut source)
from prelude.Clay.Selector import Pseudo  #12 (line in Coconut source)
from prelude.Clay.Selector import PseudoElem  #12 (line in Coconut source)
from prelude.Clay.Selector import PseudoFunc  #12 (line in Coconut source)
from prelude.Clay.Selector import Path  #12 (line in Coconut source)
from prelude.Clay.Selector import refinement  #12 (line in Coconut source)
from prelude.Clay.Selector import Refined  #12 (line in Coconut source)
from prelude.Clay.Selector import Selected  #12 (line in Coconut source)
from prelude.Clay.Selector import Selector  #12 (line in Coconut source)
from prelude.Clay.Selector import selector  #12 (line in Coconut source)
from prelude.Clay.Selector import Sibling  #12 (line in Coconut source)
from prelude.Clay.Selector import Star  #12 (line in Coconut source)
from prelude.Clay.Selector import star  #12 (line in Coconut source)
from prelude.Clay.Selector import with_  #12 (line in Coconut source)
from prelude.Clay.Stylesheet import App  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Comment  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Face  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Feature  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Import  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Important  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Keyframe  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Keyframes  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import MediaQuery  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Modifier  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Nested  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Not  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Pop  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Property  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Query  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Root  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Rule  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import runS  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Self  #42 (line in Coconut source)
from prelude.Clay.Stylesheet import Sub  #42 (line in Coconut source)


class Config(_coconut.NamedTuple("Config", [("indentation", 'str'), ("newline", 'str'), ("sep", 'str'), ("lbrace", 'str'), ("rbrace", 'str'), ("finalSemicolon", 'bool'), ("warn", 'bool'), ("align", 'bool'), ("banner", 'bool'), ("comments", 'bool')])):  #66 (line in Coconut source)
    """
    data Config
    -- how to show styles
    """  #81 (line in Coconut source)


    #: pretty :: Config
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('indentation', 'newline', 'sep', 'lbrace', 'rbrace', 'finalSemicolon', 'warn', 'align', 'banner', 'comments')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        indentation: str  #66 (line in Coconut source)
        newline: str  #66 (line in Coconut source)
        sep: str  #66 (line in Coconut source)
        lbrace: str  #66 (line in Coconut source)
        rbrace: str  #66 (line in Coconut source)
        finalSemicolon: bool  #66 (line in Coconut source)
        warn: bool  #66 (line in Coconut source)
        align: bool  #66 (line in Coconut source)
        banner: bool  #66 (line in Coconut source)
        comments: bool  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indentation, newline, sep, lbrace, rbrace, finalSemicolon, warn, align, banner, comments,) = _coconut.data_field_getters(10)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    def __new__(cls,  #66 (line in Coconut source)
        indentation: str="",  #67 (line in Coconut source)
        newline: str="",  #68 (line in Coconut source)
        sep: str="",  #69 (line in Coconut source)
        lbrace: str="{",  #70 (line in Coconut source)
        rbrace: str="}",  #71 (line in Coconut source)
        finalSemicolon: bool=False,  #72 (line in Coconut source)
        warn: bool=False,  #73 (line in Coconut source)
        align: bool=False,  #74 (line in Coconut source)
        banner: bool=False,  #75 (line in Coconut source)
        comments: bool=False):  #76 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (indentation, newline, sep, lbrace, rbrace, finalSemicolon, warn, align, banner, comments))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9]}  #66 (line in Coconut source)
        _field_defaults = {"indentation": __new__.__defaults__[0], "newline": __new__.__defaults__[1], "sep": __new__.__defaults__[2], "lbrace": __new__.__defaults__[3], "rbrace": __new__.__defaults__[4], "finalSemicolon": __new__.__defaults__[5], "warn": __new__.__defaults__[6], "align": __new__.__defaults__[7], "banner": __new__.__defaults__[8], "comments": __new__.__defaults__[9]}  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indentation', 'newline', 'sep', 'lbrace', 'rbrace', 'finalSemicolon', 'warn', 'align', 'banner', 'comments'))  #66 (line in Coconut source)

pretty = Config("  ", "\n", " ", "{", "}", True, True, True, True, True)  #85 (line in Coconut source)

#: compact :: Config
#: -- without anything that isn't needed
compact = Config()  #89 (line in Coconut source)

#: htmlInline :: Config
#: -- for an element's style attribute, which has no selectors
htmlInline = Config(lbrace="", rbrace="")  #93 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def render(*css: T.Any) -> str:  #96 (line in Coconut source)
    """
    render :: Css -> Text
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(renderWith)(pretty, [], *css)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def renderWith(cfg: Config, apps: _coconut.typing.Sequence[App], *css: T.Any) -> str:  #103 (line in Coconut source)
    """
    renderWith :: Config -> [App] -> Css -> Text
    -- renderWith(compact, [], css) is short, and renderWith(htmlInline, [], css) is for an attribute
    """  #107 (line in Coconut source)
    _coconut_where_text_0 = _rules(cfg, list(apps), [*flatten(map(runS, css)),])  #109 (line in Coconut source)


    if cfg.banner:  #108 (line in Coconut source)
        return _coconut_tail_call_of(withBanner)(_coconut_where_text_0)  #108 (line in Coconut source)
    return _coconut_where_text_0  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderWith)  #103 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def putCss(*css: T.Any) -> IO[Unit]:  #112 (line in Coconut source)
    """
    putCss :: Css -> IO ()
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(render(*css))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putCss)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def renderSelector(s: Selected) -> str:  #119 (line in Coconut source)
    """
    renderSelector :: Selector -> Text
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(_selector)(compact, selector(s))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSelector)  #119 (line in Coconut source)


def renderRefinement(r: Refined) -> _coconut.typing.Sequence[str]:  #126 (line in Coconut source)
    """
    renderRefinement :: Refinement -> [Text]
    """  #129 (line in Coconut source)
    return [_predicate(p) for p in refinement(r).unFilter]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderRefinement)  #126 (line in Coconut source)


def withBanner(text: str) -> str:  #133 (line in Coconut source)
    """
    withBanner :: Text -> Text
    """  #136 (line in Coconut source)
    return text + "\n/* Generated with Clay, http://fvisser.nl/clay */"  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBanner)  #133 (line in Coconut source)


def _rules(cfg: Config, apps: _coconut.typing.Sequence[App], rules: _coconut.typing.Sequence[Rule]) -> str:  #140 (line in Coconut source)
    return "".join([  #140 (line in Coconut source)
        _block(cfg, apps, [r for r in rules if (isinstance)(r, Property)]),  #141 (line in Coconut source)
        cfg.newline,  #142 (line in Coconut source)
        *(f"@import url({r.url});{cfg.newline}" for r in rules if (isinstance)(r, Import)),  #143 (line in Coconut source)
        *(_keyframes(cfg, r.keyframes) for r in rules if (isinstance)(r, Keyframe)),  #144 (line in Coconut source)
        *("@font-face" + _rules(cfg, [], r.rules) for r in rules if (isinstance)(r, Face)),  #145 (line in Coconut source)
        *(_rules(cfg, [r.app, *apps], r.rules) for r in rules if (isinstance)(r, Nested)),  #146 (line in Coconut source)
        *(_query(cfg, r.query, apps, r.rules) for r in rules if (isinstance)(r, Query))])  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rules)  #140 (line in Coconut source)


def _keyframes(cfg: Config, frames: Keyframes) -> str:  #151 (line in Coconut source)
    _coconut_where_nl_0 = cfg.newline  #155 (line in Coconut source)
    _coconut_where_shown_0 = "".join(  #156 (line in Coconut source)
        (f"{cssNumberText(at)}% {_rules(cfg, [], rules)}" for at, rules in frames.frames))  #157 (line in Coconut source)


    return "".join(  #151 (line in Coconut source)
        (f"@{browser}keyframes {frames.name}{_coconut_where_nl_0}{cfg.lbrace}{_coconut_where_nl_0}{_coconut_where_shown_0}{cfg.rbrace}{_coconut_where_nl_0}{_coconut_where_nl_0}"  #152 (line in Coconut source)
        for browser, _ in T.cast(Prefixed, browsers).unPrefixed))  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keyframes)  #151 (line in Coconut source)


def _query(cfg: Config, query: MediaQuery, apps: _coconut.typing.Sequence[App], rules: _coconut.typing.Sequence[Rule]) -> str:  #161 (line in Coconut source)
    nl = cfg.newline  #162 (line in Coconut source)
    return f"{_media_query(query)}{nl}{cfg.lbrace}{nl}{_rules(cfg, apps, rules)}{cfg.rbrace}{nl}"  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #161 (line in Coconut source)


def _media_query(query: MediaQuery) -> str:  #166 (line in Coconut source)
    return "".join([  #166 (line in Coconut source)
        "@media ",  #167 (line in Coconut source)
        "" if query.notOrOnly is None else "not " if query.notOrOnly == Not() else "only ",  #168 (line in Coconut source)
        plain(query.mediaType.unValue),  #169 (line in Coconut source)
        *(" and " + _feature(f) for f in query.features)])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_media_query)  #166 (line in Coconut source)


def _feature(feature: Feature) -> str:  #174 (line in Coconut source)
    return f"({feature.name})" if feature.val is None else (  #175 (line in Coconut source)
        f"({feature.name}: {plain(feature.val.unValue)})")  #176 (line in Coconut source)


# Properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feature)  #174 (line in Coconut source)


class _coconut_union__Line(_coconut.union_base):  #183 (line in Coconut source)
    """
    data Representation = Warning Text | KeyValRep [Modifier] Text Text
    """  #186 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Warning], _coconut.typing.Type[_KeyVal]], ...]]'  #183 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Line]]'  #183 (line in Coconut source)
    else:  #183 (line in Coconut source)
        _coconut_union_variants = ('_Warning', '_KeyVal')  #183 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Line = _coconut.class_named(_coconut_py_str('_Line'))(_coconut_union__Line)  #183 (line in Coconut source)
class _Warning(_coconut_union__Line, _coconut.NamedTuple("_Warning", [("name", 'str')]), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('name',)  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        name: str  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #187 (line in Coconut source)
class _KeyVal(_coconut_union__Line, _coconut.NamedTuple("_KeyVal", [("modifiers", '_coconut.typing.Sequence[Modifier]'), ("name", 'str'), ("val", 'str')]), _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('modifiers', 'name', 'val')  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        modifiers: _coconut.typing.Sequence[Modifier]  #188 (line in Coconut source)
        name: str  #188 (line in Coconut source)
        val: str  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (modifiers, name, val,) = _coconut.data_field_getters(3)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('modifiers', 'name', 'val'))  #188 (line in Coconut source)


if TYPE_CHECKING:  #183 (line in Coconut source)
    _Line = _Warning | _KeyVal  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    _coconut_union__Line.__union_variants__ = (_Warning, _KeyVal)  #183 (line in Coconut source)
    _coconut_union__Line.__union__ = _coconut_union__Line  #183 (line in Coconut source)
    _Line = _coconut_union__Line  #183 (line in Coconut source)

def _block(cfg: Config, apps: _coconut.typing.Sequence[App], props: _coconut.typing.Sequence[Property]) -> str:  #191 (line in Coconut source)
    def _coconut_match_comp_0(_coconut_match_comp_item_0):  #191 (line in Coconut source)
        _coconut_match_check_0 = False  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_match_set_name_ms = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_sentinel  #191 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #191 (line in Coconut source)
            ms = _coconut_sentinel  #191 (line in Coconut source)
            k = _coconut_sentinel  #191 (line in Coconut source)
            v = _coconut_sentinel  #191 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_comp_item_0, Property):  #191 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_comp_item_0, Property, 'Property', 3)  # type: _coconut_matched_fields  #191 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #191 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_match_temp_0[0]  #191 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_0[1]  #191 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_0[2]  #191 (line in Coconut source)
                _coconut_match_check_0 = True  #191 (line in Coconut source)
        if _coconut_match_check_0:  #191 (line in Coconut source)
            ms = _coconut_match_set_name_ms  #191 (line in Coconut source)
            k = _coconut_match_set_name_k  #191 (line in Coconut source)
            v = _coconut_match_set_name_v  #191 (line in Coconut source)

        if _coconut_match_check_0 is False:  #191 (line in Coconut source)
            raise _coconut_MatchError('+ _lines(cfg, [*flatten(_collect(ms, k, v.unValue) for Property(ms, k, v) in props)])', _coconut_match_comp_item_0)  #191 (line in Coconut source)

        return (ms, k, v)  #195 (line in Coconut source)


    return (  #191 (line in Coconut source)
        "" if not props  #192 (line in Coconut source)
        else _selector(cfg, _merged(apps))  #193 (line in Coconut source)
        + cfg.newline + cfg.lbrace + cfg.newline  #194 (line in Coconut source)
        + _lines(cfg, [*flatten((_collect(ms, k, v.unValue) for _coconut_match_comp_item_0 in props for (ms, k, v) in (_coconut_match_comp_0(_coconut_match_comp_item_0),))),])  #195 (line in Coconut source)
        + cfg.rbrace + cfg.newline)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #191 (line in Coconut source)


if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def _merged(apps: _coconut.typing.Sequence[App]) -> Selector:  #200 (line in Coconut source)
        """What the styles inside of all of these are for."""  #200 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Self, 'Self', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Self, 'Self', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Root, 'Root', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Pop, 'Pop', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _S.Child, '_S.Child', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Sub, 'Sub', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _S.Child, '_S.Child', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Sub, 'Sub', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        if _coconut.isinstance(apps, _coconut.abc.Sequence) and not _coconut.isinstance(apps, (_coconut.str, _coconut.bytes)) and _coconut.len(apps) == 0:  #203 (line in Coconut source)
            return selector("")  #203 (line in Coconut source)
        if _coconut.isinstance(apps, _coconut.abc.Sequence) and not _coconut.isinstance(apps, (_coconut.str, _coconut.bytes)) and _coconut.len(apps) == 1 and _coconut.bool():  #204 (line in Coconut source)
            _coconut_case_item_0 = apps[0]  # pyright: ignore[reportGeneralTypeIssues]  #204 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Self)  #204 (line in Coconut source)
            _coconut_case_r_0 = _coconut.data_fields_tuple(_coconut.fields_of(Self)(_coconut_case_item_0))[0]  #204 (line in Coconut source)
            return (with_)(star, _coconut_case_r_0)  #204 (line in Coconut source)
        if _coconut.isinstance(apps, _coconut.abc.Sequence) and not _coconut.isinstance(apps, (_coconut.str, _coconut.bytes)) and _coconut.len(apps) >= 1 and _coconut.bool():  #205 (line in Coconut source)
            _coconut_case_item_1 = apps[0]  # pyright: ignore[reportGeneralTypeIssues]  #205 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Self)  #205 (line in Coconut source)
            _coconut_case_r_1 = _coconut.data_fields_tuple(_coconut.fields_of(Self)(_coconut_case_item_1))[0]  #205 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(apps)[1:]  #205 (line in Coconut source)
            return (with_)(_merged(_coconut_case_rest_0), _coconut_case_r_1)  #205 (line in Coconut source)
        if _coconut.isinstance(apps, _coconut.abc.Sequence) and not _coconut.isinstance(apps, (_coconut.str, _coconut.bytes)) and _coconut.len(apps) >= 1 and _coconut.bool():  #206 (line in Coconut source)
            _coconut_case_item_2 = apps[0]  # pyright: ignore[reportGeneralTypeIssues]  #206 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Root)  #206 (line in Coconut source)
            _coconut_case_s_0 = _coconut.data_fields_tuple(_coconut.fields_of(Root)(_coconut_case_item_2))[0]  #206 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(apps)[1:]  #206 (line in Coconut source)
            return _coconut_case_s_0**_merged(_coconut_case_rest_1)  #206 (line in Coconut source)
        # (as in Haskell, where the Pop itself is one of those that are left out)
        _coconut_case_item_3 = apps  #208 (line in Coconut source)
        if _coconut.bool():  #208 (line in Coconut source)
            _coconut_case_apps_0 = _coconut_sentinel  #208 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #208 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #208 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #208 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Pop)  #208 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Pop)(_coconut_case_item_4))[0]  #208 (line in Coconut source)
            return _merged(_coconut_case_apps_0[n:]) if n > 0 else _merged(_coconut_case_apps_0[1:])  #208 (line in Coconut source)
        if (_coconut.isinstance(apps, _coconut.abc.Sequence) and not _coconut.isinstance(apps, (_coconut.str, _coconut.bytes)) and _coconut.len(apps) == 1 or _coconut.isinstance(apps, _coconut.abc.Sequence) and not _coconut.isinstance(apps, (_coconut.str, _coconut.bytes)) and _coconut.len(apps) == 1) and _coconut.bool():  #209 (line in Coconut source)
            _coconut_case_s_1 = _coconut_sentinel  #209 (line in Coconut source)
            return _coconut_case_s_1  #209 (line in Coconut source)
        if _coconut.isinstance(apps, _coconut.abc.Sequence) and not _coconut.isinstance(apps, (_coconut.str, _coconut.bytes)) and _coconut.len(apps) >= 1 and _coconut.bool():  #210 (line in Coconut source)
            _coconut_case_item_5 = apps[0]  # pyright: ignore[reportGeneralTypeIssues]  #210 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _S.Child)  #210 (line in Coconut source)
            _coconut_case_s_2 = _coconut.data_fields_tuple(_coconut.fields_of(_S.Child)(_coconut_case_item_5))[0]  #210 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(apps)[1:]  #210 (line in Coconut source)
            return _merged(_coconut_case_rest_2) >> _coconut_case_s_2  #210 (line in Coconut source)
        if _coconut.isinstance(apps, _coconut.abc.Sequence) and not _coconut.isinstance(apps, (_coconut.str, _coconut.bytes)) and _coconut.len(apps) >= 1 and _coconut.bool():  #211 (line in Coconut source)
            _coconut_case_item_6 = apps[0]  # pyright: ignore[reportGeneralTypeIssues]  #211 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Sub)  #211 (line in Coconut source)
            _coconut_case_s_3 = _coconut.data_fields_tuple(_coconut.fields_of(Sub)(_coconut_case_item_6))[0]  #211 (line in Coconut source)
            _coconut_case_rest_3 = _coconut.list(apps)[1:]  #211 (line in Coconut source)
            return _merged(_coconut_case_rest_3)**_coconut_case_s_3  #211 (line in Coconut source)


        raise _coconut.NotImplementedError  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('0 apps', {"apps": '_coconut.typing.Sequence[App]', "return": 'Selector'})  #200 (line in Coconut source)
    def _merged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """What the styles inside of all of these are for."""  #200 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #200 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #200 (line in Coconut source)
        while True:  #200 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #200 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

            _coconut_match_iterators_0 = _coconut_match_iterators()  #200 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #200 (line in Coconut source)
            if not _coconut_match_check_1:  #203 (line in Coconut source)
                if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #203 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 0):  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_1 = True  #203 (line in Coconut source)
                if _coconut_match_check_1:  #203 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #203 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #203 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #203 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)

                    return _coconut_tail_call_of(selector)("")  #203 (line in Coconut source)

            if not _coconut_match_check_1:  #204 (line in Coconut source)
                if not TYPE_CHECKING:  #204 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 1 else -1  #204 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #204 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #204 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #204 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 1):  #204 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #204 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_3, Self):  #204 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Self, 'Self', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                                if _coconut_match_temp_4 is not None:  #204 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_4[0]  #204 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #204 (line in Coconut source)
                                        _coconut_match_check_1 = True  #204 (line in Coconut source)
                    if _coconut_match_check_1:  #204 (line in Coconut source)
                        r = _coconut_match_set_name_r  #204 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #204 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #204 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #204 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Self(r)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #204 (line in Coconut source)

                        return _coconut_tail_call_of((with_))(star, r)  #204 (line in Coconut source)

            if not _coconut_match_check_1:  #205 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #205 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #205 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #205 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) >= 1):  #205 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #205 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Self):  #205 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Self, 'Self', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut.list(_coconut_match_temp_5)[1:]  #205 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #205 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_7[0]  #205 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_8  #205 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                                        _coconut_match_check_1 = True  #205 (line in Coconut source)
                    if _coconut_match_check_1:  #205 (line in Coconut source)
                        r = _coconut_match_set_name_r  #205 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #205 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #205 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #205 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #205 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Self(r)] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #205 (line in Coconut source)

                        return _coconut_tail_call_of((with_))(_merged(rest), r)  #205 (line in Coconut source)

            if not _coconut_match_check_1:  #206 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #206 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #206 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) >= 1):  #206 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[0]  #206 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, Root):  #206 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Root, 'Root', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                                _coconut_match_temp_12 = _coconut.list(_coconut_match_temp_9)[1:]  #206 (line in Coconut source)
                                if _coconut_match_temp_11 is not None:  #206 (line in Coconut source)
                                    _coconut_match_set_name_s = _coconut_match_temp_11[0]  #206 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_12  #206 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                                        _coconut_match_check_1 = True  #206 (line in Coconut source)
                    if _coconut_match_check_1:  #206 (line in Coconut source)
                        s = _coconut_match_set_name_s  #206 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #206 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #206 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #206 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #206 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Root(s)] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)

                        return s**_merged(rest)  #206 (line in Coconut source)


            if not _coconut_match_check_1:  #208 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("apps" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("apps")  #208 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_13) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Iterable)):  #208 (line in Coconut source)
                        _coconut_match_set_name_apps = _coconut_match_temp_13  #208 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_13), _coconut_match_temp_13))  #208 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_14) >= 1:  #208 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #208 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_15, Pop):  #208 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Pop, 'Pop', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                                if _coconut_match_temp_16 is not None:  #208 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_16[0]  #208 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #208 (line in Coconut source)
                                        _coconut_match_check_1 = True  #208 (line in Coconut source)
                if _coconut_match_check_1:  #208 (line in Coconut source)
                    apps = _coconut_match_set_name_apps  #208 (line in Coconut source)
                    n = _coconut_match_set_name_n  #208 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #208 (line in Coconut source)
                        apps, = _coconut_match_iterators_0.finish((0,), apps)  #208 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types))):  #208 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Pop(n), *_] as apps)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #208 (line in Coconut source)

                    if n > 0:  #208 (line in Coconut source)
                        try:  #208 (line in Coconut source)
                            _coconut_tre_check_0 = _merged is _coconut_recursive_func_0  #208 (line in Coconut source)
                        except _coconut.NameError:  #208 (line in Coconut source)
                            _coconut_tre_check_0 = False  #208 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #208 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(apps[n:])  #208 (line in Coconut source)
                            continue  #208 (line in Coconut source)
                        else:  #208 (line in Coconut source)
                            return _coconut_tail_call_of(_merged)(apps[n:])  #208 (line in Coconut source)
                    try:  #208 (line in Coconut source)
                        _coconut_tre_check_0 = _merged is _coconut_recursive_func_0  #208 (line in Coconut source)
                    except _coconut.NameError:  #208 (line in Coconut source)
                        _coconut_tre_check_0 = False  #208 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #208 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(apps[1:])  #208 (line in Coconut source)
                        continue  #208 (line in Coconut source)
                    else:  #208 (line in Coconut source)
                        return _coconut_tail_call_of(_merged)(apps[1:])  #208 (line in Coconut source)


            if not _coconut_match_check_1:  #209 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
                if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_1 = True  #209 (line in Coconut source)
                _coconut_match_temp_18 = False  #209 (line in Coconut source)
                _coconut_match_temp_19 = False  #209 (line in Coconut source)
                if _coconut_match_check_1:  #209 (line in Coconut source)
                    _coconut_match_check_1 = False  #209 (line in Coconut source)
                    if not _coconut_match_check_1:  #209 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 1):  #209 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_17[0]  #209 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_20, _S.Child):  #209 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, _S.Child, '_S.Child', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                                if _coconut_match_temp_21 is not None:  #209 (line in Coconut source)
                                    _coconut_match_set_name_s = _coconut_match_temp_21[0]  #209 (line in Coconut source)
                                    _coconut_match_check_1 = True  #209 (line in Coconut source)
                        if _coconut_match_check_1:  #209 (line in Coconut source)
                            s = _coconut_match_set_name_s  #209 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #209 (line in Coconut source)
                            _coconut_match_temp_18 = True  #209 (line in Coconut source)

                    if not _coconut_match_check_1:  #209 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_17  #209 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 1):  #209 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_22[0]  #209 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_23, Sub):  #209 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Sub, 'Sub', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                                if _coconut_match_temp_24 is not None:  #209 (line in Coconut source)
                                    _coconut_match_set_name_s = _coconut_match_temp_24[0]  #209 (line in Coconut source)
                                    _coconut_match_check_1 = True  #209 (line in Coconut source)
                        if _coconut_match_check_1:  #209 (line in Coconut source)
                            s = _coconut_match_set_name_s  #209 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #209 (line in Coconut source)
                            _coconut_match_temp_19 = True  #209 (line in Coconut source)

                if _coconut_match_check_1:  #209 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #209 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #209 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (_coconut_match_temp_18 or _coconut_match_temp_19):  #209 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([_S.Child(s)] | [Sub(s)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)

                    return s  #209 (line in Coconut source)

            if not _coconut_match_check_1:  #210 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
                if _coconut_match_args_len == 1:  #210 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #210 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) >= 1):  #210 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25[0]  #210 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_26, _S.Child):  #210 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, _S.Child, '_S.Child', 1)  # type: _coconut_matched_fields  #210 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.list(_coconut_match_temp_25)[1:]  #210 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #210 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_27[0]  #210 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_28  #210 (line in Coconut source)
                                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                                    _coconut_match_check_1 = True  #210 (line in Coconut source)
                if _coconut_match_check_1:  #210 (line in Coconut source)
                    s = _coconut_match_set_name_s  #210 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #210 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #210 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #210 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #210 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([_S.Child(s)] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #210 (line in Coconut source)

                    return _merged(rest) >> s  #210 (line in Coconut source)

            if not _coconut_match_check_1:  #211 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #211 (line in Coconut source)
                if _coconut_match_args_len == 1:  #211 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #211 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) >= 1):  #211 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29[0]  #211 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_30, Sub):  #211 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Sub, 'Sub', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut.list(_coconut_match_temp_29)[1:]  #211 (line in Coconut source)
                            if _coconut_match_temp_31 is not None:  #211 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_31[0]  #211 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_32  #211 (line in Coconut source)
                                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                                    _coconut_match_check_1 = True  #211 (line in Coconut source)
                if _coconut_match_check_1:  #211 (line in Coconut source)
                    s = _coconut_match_set_name_s  #211 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #211 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #211 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #211 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #211 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([Sub(s)] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)

                    return _merged(rest)**s  #211 (line in Coconut source)



            if _coconut_match_check_1 is False:  #200 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _merged', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)
            return None  #200 (line in Coconut source)

    _coconut_recursive_func_0 = _merged  #200 (line in Coconut source)



if TYPE_CHECKING:  #214 (line in Coconut source)
    def _collect(ms: _coconut.typing.Sequence[Modifier], k: Prefix, v: Prefix) -> _coconut.typing.Sequence[_Line]:  #214 (line in Coconut source)
        """A property, once for each browser that it's different in."""  #214 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Prefixed, 'Prefixed', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Prefixed, 'Prefixed', 1)  # type: _coconut_matched_fields  #219 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Prefixed, 'Prefixed', 1)  # type: _coconut_matched_fields  #220 (line in Coconut source)
        if _coconut.isinstance(k, str) and _coconut.isinstance(v, str):  #217 (line in Coconut source)
            _coconut_case_k_0 = k  #217 (line in Coconut source)
            _coconut_case_v_0 = v  #217 (line in Coconut source)
            return [_KeyVal(ms, _coconut_case_k_0, _coconut_case_v_0),]  #217 (line in Coconut source)
        if _coconut.isinstance(k, Prefixed) and _coconut.isinstance(v, str):  #218 (line in Coconut source)
            _coconut_case_v_1 = _coconut_sentinel  #218 (line in Coconut source)
            _coconut_case_ks_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prefixed)(k))[0]  #218 (line in Coconut source)
            return [_KeyVal(ms, p + k, _coconut_case_v_1) for p, k in _coconut_case_ks_0]  #218 (line in Coconut source)
        if _coconut.isinstance(k, str) and _coconut.isinstance(v, Prefixed):  #219 (line in Coconut source)
            _coconut_case_k_1 = _coconut_sentinel  #219 (line in Coconut source)
            _coconut_case_vs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prefixed)(v))[0]  #219 (line in Coconut source)
            return [_KeyVal(ms, _coconut_case_k_1, p + v) for p, v in _coconut_case_vs_0]  #219 (line in Coconut source)
        if _coconut.isinstance(k, Prefixed) and _coconut.isinstance(v, Prefixed):  #220 (line in Coconut source)
            _coconut_case_ks_1 = _coconut.data_fields_tuple(_coconut.fields_of(Prefixed)(k))[0]  #220 (line in Coconut source)
            _coconut_case_vs_1 = _coconut.data_fields_tuple(_coconut.fields_of(Prefixed)(v))[0]  #220 (line in Coconut source)
            _coconut_where_values_0 = dict(_coconut_case_vs_1)  #224 (line in Coconut source)


            return [_KeyVal(ms, p + k, p + _coconut_where_values_0[p]) if p in _coconut_where_values_0 else _Warning(p + k)  #221 (line in Coconut source)
                for p, k in _coconut_case_ks_1]  #222 (line in Coconut source)

        raise _coconut.NotImplementedError  #214 (line in Coconut source)
else:  #214 (line in Coconut source)
    @_coconut_match_params('0 ms, k, v', {"ms": '_coconut.typing.Sequence[Modifier]', "k": 'Prefix', "v": 'Prefix', "return": '_coconut.typing.Sequence[_Line]'})  #214 (line in Coconut source)
    def _collect(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """A property, once for each browser that it's different in."""  #214 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
        if not _coconut_match_check_2:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("ms" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ms")  #217 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #217 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #217 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_match_temp_33  #217 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_34, str):  #217 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_34  #217 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_35, str):  #217 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_35  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_2 = True  #217 (line in Coconut source)
            if _coconut_match_check_2:  #217 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #217 (line in Coconut source)
                k = _coconut_match_set_name_k  #217 (line in Coconut source)
                v = _coconut_match_set_name_v  #217 (line in Coconut source)

                return [_KeyVal(ms, k, v),]  #217 (line in Coconut source)

        if not _coconut_match_check_2:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ms" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_match_args[0]  #218 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #218 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Prefixed):  #218 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Prefixed, 'Prefixed', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #218 (line in Coconut source)
                        _coconut_match_set_name_ks = _coconut_match_temp_38[0]  #218 (line in Coconut source)
                        if (isinstance)(_coconut_match_temp_37, str):  #218 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_37  #218 (line in Coconut source)
                            if not _coconut_match_kwargs:  #218 (line in Coconut source)
                                _coconut_match_check_2 = True  #218 (line in Coconut source)
            if _coconut_match_check_2:  #218 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #218 (line in Coconut source)
                ks = _coconut_match_set_name_ks  #218 (line in Coconut source)
                v = _coconut_match_set_name_v  #218 (line in Coconut source)

                return [_KeyVal(ms, p + k, v) for p, k in ks]  #218 (line in Coconut source)

        if not _coconut_match_check_2:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ms" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs):  #219 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_match_args[0]  #219 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2]  #219 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[1], str)) and (_coconut.isinstance(_coconut_match_temp_39, Prefixed)):  #219 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_args[1]  #219 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Prefixed, 'Prefixed', 1)  # type: _coconut_matched_fields  #219 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #219 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_40[0]  #219 (line in Coconut source)
                        if not _coconut_match_kwargs:  #219 (line in Coconut source)
                            _coconut_match_check_2 = True  #219 (line in Coconut source)
            if _coconut_match_check_2:  #219 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #219 (line in Coconut source)
                k = _coconut_match_set_name_k  #219 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #219 (line in Coconut source)

                return [_KeyVal(ms, k, p + v) for p, v in vs]  #219 (line in Coconut source)

        if not _coconut_match_check_2:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ms" not in _coconut_match_kwargs):  #220 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_match_args[0]  #220 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1]  #220 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2]  #220 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_41, Prefixed)) and (_coconut.isinstance(_coconut_match_temp_42, Prefixed)):  #220 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Prefixed, 'Prefixed', 1)  # type: _coconut_matched_fields  #220 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, Prefixed, 'Prefixed', 1)  # type: _coconut_matched_fields  #220 (line in Coconut source)
                    if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #220 (line in Coconut source)
                        _coconut_match_set_name_ks = _coconut_match_temp_43[0]  #220 (line in Coconut source)
                        _coconut_match_set_name_vs = _coconut_match_temp_44[0]  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_2 = True  #220 (line in Coconut source)
            if _coconut_match_check_2:  #220 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #220 (line in Coconut source)
                ks = _coconut_match_set_name_ks  #220 (line in Coconut source)
                vs = _coconut_match_set_name_vs  #220 (line in Coconut source)

                _coconut_where_values_0 = dict(vs)  #224 (line in Coconut source)


                return [_KeyVal(ms, p + k, p + _coconut_where_values_0[p]) if p in _coconut_where_values_0 else _Warning(p + k)  #221 (line in Coconut source)
                    for p, k in ks]  #222 (line in Coconut source)


        if _coconut_match_check_2 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _collect', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




def _lines(cfg: Config, lines: _coconut.typing.Sequence[_Line]) -> str:  #227 (line in Coconut source)
    width = 1 + max((len(x.name) for x in lines if (isinstance)(x, _KeyVal)), default=0)  #228 (line in Coconut source)
    return (  #229 (line in Coconut source)
        f";{cfg.newline}".join((_line(cfg, width, x) for x in lines))  #230 (line in Coconut source)
        + (";" if cfg.finalSemicolon else "")  #231 (line in Coconut source)
        + cfg.newline)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #227 (line in Coconut source)


if TYPE_CHECKING:  #236 (line in Coconut source)
    def _line(cfg: Config, width: int, line: _Line) -> str:  #236 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #236 (line in Coconut source)
            if _coconut.isinstance(line, _Warning) or _coconut.isinstance(line, _KeyVal):  #236 (line in Coconut source)
                pass  #236 (line in Coconut source)
            else:  #236 (line in Coconut source)
                _coconut.match_must_be_total(line)  #236 (line in Coconut source)
        if _coconut.isinstance(line, _Warning):  #238 (line in Coconut source)
            _coconut_case_name_0 = line.name  #238 (line in Coconut source)
            return f"{cfg.indentation}/* no value for {_coconut_case_name_0} */{cfg.newline}" if cfg.warn else ""  #239 (line in Coconut source)
        if _coconut.isinstance(line, _KeyVal):  #240 (line in Coconut source)
            ms = line.modifiers  #240 (line in Coconut source)
            _coconut_case_name_1 = line.name  #240 (line in Coconut source)
            val = line.val  #240 (line in Coconut source)
            return "".join([  #240 (line in Coconut source)
                cfg.indentation,  #241 (line in Coconut source)
                _coconut_case_name_1.ljust(width) if cfg.align else _coconut_case_name_1,  #242 (line in Coconut source)
                ":",  #243 (line in Coconut source)
                cfg.sep,  #244 (line in Coconut source)
                val,  #245 (line in Coconut source)
                " !important" if Important() in ms else "",  #246 (line in Coconut source)
                *(f" /* {m.text} */" for m in ms if (isinstance)(m, Comment) and cfg.comments)])  #247 (line in Coconut source)


        # Selectors:


        raise _coconut.NotImplementedError  #236 (line in Coconut source)
else:  #236 (line in Coconut source)
    @_coconut_match_params('3 cfg, width, line', {"cfg": 'Config', "width": 'int', "line": '_Line', "return": 'str'})  #236 (line in Coconut source)
    def _line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        if not _coconut_match_check_3:  #238 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cfg" not in _coconut_match_kwargs):  #238 (line in Coconut source)
                _coconut_match_set_name_cfg = _coconut_match_args[0]  #238 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, _Warning):  #238 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is _Warning and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, _Warning, '_Warning', 1)  #238 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_46[0]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_3 = True  #238 (line in Coconut source)
            if _coconut_match_check_3:  #238 (line in Coconut source)
                cfg = _coconut_match_set_name_cfg  #238 (line in Coconut source)
                name = _coconut_match_set_name_name  #238 (line in Coconut source)

                return f"{cfg.indentation}/* no value for {name} */{cfg.newline}" if cfg.warn else ""  #239 (line in Coconut source)

        if not _coconut_match_check_3:  #240 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("cfg" not in _coconut_match_kwargs) and ("width" not in _coconut_match_kwargs):  #240 (line in Coconut source)
                _coconut_match_set_name_cfg = _coconut_match_args[0]  #240 (line in Coconut source)
                _coconut_match_set_name_width = _coconut_match_args[1]  #240 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, _KeyVal):  #240 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is _KeyVal and _coconut.len(_coconut_match_temp_47) == 3 else _coconut_match_data_fields(_coconut_match_temp_47, _KeyVal, '_KeyVal', 3)  #240 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #240 (line in Coconut source)
                        _coconut_match_set_name_ms = _coconut_match_temp_48[0]  #240 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_48[1]  #240 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_48[2]  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_3 = True  #240 (line in Coconut source)
            if _coconut_match_check_3:  #240 (line in Coconut source)
                cfg = _coconut_match_set_name_cfg  #240 (line in Coconut source)
                width = _coconut_match_set_name_width  #240 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #240 (line in Coconut source)
                name = _coconut_match_set_name_name  #240 (line in Coconut source)
                val = _coconut_match_set_name_val  #240 (line in Coconut source)

                return "".join([  #240 (line in Coconut source)
                    cfg.indentation,  #241 (line in Coconut source)
                    name.ljust(width) if cfg.align else name,  #242 (line in Coconut source)
                    ":",  #243 (line in Coconut source)
                    cfg.sep,  #244 (line in Coconut source)
                    val,  #245 (line in Coconut source)
                    " !important" if Important() in ms else "",  #246 (line in Coconut source)
                    *(f" /* {m.text} */" for m in ms if (isinstance)(m, Comment) and cfg.comments)])  #247 (line in Coconut source)






        if _coconut_match_check_3 is False:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _line', _coconut_match_args, _coconut_match_kwargs)  #236 (line in Coconut source)




def _selector(cfg: Config, s: Selector) -> str:  #254 (line in Coconut source)
    return "" if not cfg.lbrace and not cfg.rbrace else f",{cfg.newline}".join(_alternatives(s))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selector)  #254 (line in Coconut source)


def _alternatives(s: Selector) -> _coconut.typing.Sequence[str]:  #258 (line in Coconut source)
    _coconut_where_refined_0 = "".join(map(_predicate, sorted(s.refinement.unFilter)))  #260 (line in Coconut source)


    return [x + _coconut_where_refined_0 for x in _paths(s.path, bool(_coconut_where_refined_0))]  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alternatives)  #258 (line in Coconut source)


def _between(sep: str, xs: Selector, ys: Selector) -> _coconut.typing.Sequence[str]:  #263 (line in Coconut source)
    return [x + sep + y for x in _alternatives(xs) for y in _alternatives(ys)]  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #263 (line in Coconut source)


if TYPE_CHECKING:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    def _paths(path: Path, refined: bool) -> _coconut.typing.Sequence[str]:  #268 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #268 (line in Coconut source)
            if _coconut.isinstance(path, _coconut.unhandled_data_type(Star, 0)[0] or Star) or _coconut.isinstance(path, _coconut.unhandled_data_type(Elem, 1)[0] or Elem) or _coconut.isinstance(path, _coconut.unhandled_data_type(Child, 2)[0] or Child) or _coconut.isinstance(path, _coconut.unhandled_data_type(Deep, 2)[0] or Deep) or _coconut.isinstance(path, _coconut.unhandled_data_type(Adjacent, 2)[0] or Adjacent) or _coconut.isinstance(path, _coconut.unhandled_data_type(Sibling, 2)[0] or Sibling) or _coconut.isinstance(path, _coconut.unhandled_data_type(Combined, 2)[0] or Combined):  #268 (line in Coconut source)
                pass  #268 (line in Coconut source)
            else:  #268 (line in Coconut source)
                _coconut.match_must_be_total(path)  #268 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Star, 'Star', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Elem, 'Elem', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Child, 'Child', 2)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Deep, 'Deep', 2)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Adjacent, 'Adjacent', 2)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Sibling, 'Sibling', 2)  # type: _coconut_matched_fields  #275 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Combined, 'Combined', 2)  # type: _coconut_matched_fields  #276 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Star, _coconut.typing.cast(Star, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #270 (line in Coconut source)
        if _coconut.is_instance(path, _coconut_case_instance_0):  #270 (line in Coconut source)
            return ["",] if refined else ["*",]  #270 (line in Coconut source)
        if _coconut.isinstance(path, Elem):  #271 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Elem)(path))[0]  #271 (line in Coconut source)
            return [name,]  #271 (line in Coconut source)
        if _coconut.isinstance(path, Child):  #272 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Child)(path))[0]  #272 (line in Coconut source)
            _coconut_case_ys_0 = _coconut.data_fields_tuple(_coconut.fields_of(Child)(path))[1]  #272 (line in Coconut source)
            return _between(" > ", _coconut_case_xs_0, _coconut_case_ys_0)  #272 (line in Coconut source)
        if _coconut.isinstance(path, Deep):  #273 (line in Coconut source)
            _coconut_case_xs_1 = _coconut.data_fields_tuple(_coconut.fields_of(Deep)(path))[0]  #273 (line in Coconut source)
            _coconut_case_ys_1 = _coconut.data_fields_tuple(_coconut.fields_of(Deep)(path))[1]  #273 (line in Coconut source)
            return _between(" ", _coconut_case_xs_1, _coconut_case_ys_1)  #273 (line in Coconut source)
        if _coconut.isinstance(path, Adjacent):  #274 (line in Coconut source)
            _coconut_case_xs_2 = _coconut.data_fields_tuple(_coconut.fields_of(Adjacent)(path))[0]  #274 (line in Coconut source)
            _coconut_case_ys_2 = _coconut.data_fields_tuple(_coconut.fields_of(Adjacent)(path))[1]  #274 (line in Coconut source)
            return _between(" + ", _coconut_case_xs_2, _coconut_case_ys_2)  #274 (line in Coconut source)
        if _coconut.isinstance(path, Sibling):  #275 (line in Coconut source)
            _coconut_case_xs_3 = _coconut.data_fields_tuple(_coconut.fields_of(Sibling)(path))[0]  #275 (line in Coconut source)
            _coconut_case_ys_3 = _coconut.data_fields_tuple(_coconut.fields_of(Sibling)(path))[1]  #275 (line in Coconut source)
            return _between(" ~ ", _coconut_case_xs_3, _coconut_case_ys_3)  #275 (line in Coconut source)
        if _coconut.isinstance(path, Combined):  #276 (line in Coconut source)
            _coconut_case_xs_4 = _coconut.data_fields_tuple(_coconut.fields_of(Combined)(path))[0]  #276 (line in Coconut source)
            _coconut_case_ys_4 = _coconut.data_fields_tuple(_coconut.fields_of(Combined)(path))[1]  #276 (line in Coconut source)
            return [*_alternatives(_coconut_case_xs_4), *_alternatives(_coconut_case_ys_4)]  #276 (line in Coconut source)


        raise _coconut.NotImplementedError  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    @_coconut_match_params('1 path, refined', {"path": 'Path', "refined": 'bool', "return": '_coconut.typing.Sequence[str]'})  #268 (line in Coconut source)
    def _paths(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #268 (line in Coconut source)
        if not _coconut_match_check_4:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("refined" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #270 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("refined")  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Star):  #270 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_49, Star, 'Star', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    _coconut_match_set_name_refined = _coconut_match_temp_50  #270 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_4 = True  #270 (line in Coconut source)
            if _coconut_match_check_4:  #270 (line in Coconut source)
                refined = _coconut_match_set_name_refined  #270 (line in Coconut source)

                return ["",] if refined else ["*",]  #270 (line in Coconut source)

        if not _coconut_match_check_4:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #271 (line in Coconut source)
            if _coconut_match_args_len == 2:  #271 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Elem):  #271 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, Elem, 'Elem', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_53[0]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_4 = True  #271 (line in Coconut source)
            if _coconut_match_check_4:  #271 (line in Coconut source)
                name = _coconut_match_set_name_name  #271 (line in Coconut source)

                return [name,]  #271 (line in Coconut source)

        if not _coconut_match_check_4:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 2:  #272 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Child):  #272 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Child, 'Child', 2)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_55[0]  #272 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_55[1]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_4 = True  #272 (line in Coconut source)
            if _coconut_match_check_4:  #272 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #272 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #272 (line in Coconut source)

                return _coconut_tail_call_of(_between)(" > ", xs, ys)  #272 (line in Coconut source)

        if not _coconut_match_check_4:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #273 (line in Coconut source)
            if _coconut_match_args_len == 2:  #273 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, Deep):  #273 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, Deep, 'Deep', 2)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #273 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_57[0]  #273 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_57[1]  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_4 = True  #273 (line in Coconut source)
            if _coconut_match_check_4:  #273 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #273 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #273 (line in Coconut source)

                return _coconut_tail_call_of(_between)(" ", xs, ys)  #273 (line in Coconut source)

        if not _coconut_match_check_4:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 2:  #274 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Adjacent):  #274 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, Adjacent, 'Adjacent', 2)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #274 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_59[0]  #274 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_59[1]  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_4 = True  #274 (line in Coconut source)
            if _coconut_match_check_4:  #274 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #274 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #274 (line in Coconut source)

                return _coconut_tail_call_of(_between)(" + ", xs, ys)  #274 (line in Coconut source)

        if not _coconut_match_check_4:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 2:  #275 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Sibling):  #275 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, Sibling, 'Sibling', 2)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_61[0]  #275 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_61[1]  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_4 = True  #275 (line in Coconut source)
            if _coconut_match_check_4:  #275 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #275 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #275 (line in Coconut source)

                return _coconut_tail_call_of(_between)(" ~ ", xs, ys)  #275 (line in Coconut source)

        if not _coconut_match_check_4:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 2:  #276 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Combined):  #276 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, Combined, 'Combined', 2)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_63[0]  #276 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_63[1]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_4 = True  #276 (line in Coconut source)
            if _coconut_match_check_4:  #276 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #276 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #276 (line in Coconut source)

                return [*_alternatives(xs), *_alternatives(ys)]  #276 (line in Coconut source)



        if _coconut_match_check_4 is False:  #268 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _paths', _coconut_match_args, _coconut_match_kwargs)  #268 (line in Coconut source)




if TYPE_CHECKING:  #279 (line in Coconut source)
    def _predicate(p: Predicate) -> str:  #279 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #279 (line in Coconut source)
            if _coconut.isinstance(p, _coconut.unhandled_data_type(Id, 1)[0] or Id) or _coconut.isinstance(p, _coconut.unhandled_data_type(Class, 1)[0] or Class) or _coconut.isinstance(p, _coconut.unhandled_data_type(Attr, 1)[0] or Attr) or _coconut.isinstance(p, _coconut.unhandled_data_type(AttrVal, 2)[0] or AttrVal) or _coconut.isinstance(p, _coconut.unhandled_data_type(AttrBegins, 2)[0] or AttrBegins) or _coconut.isinstance(p, _coconut.unhandled_data_type(AttrEnds, 2)[0] or AttrEnds) or _coconut.isinstance(p, _coconut.unhandled_data_type(AttrContains, 2)[0] or AttrContains) or _coconut.isinstance(p, _coconut.unhandled_data_type(AttrSpace, 2)[0] or AttrSpace) or _coconut.isinstance(p, _coconut.unhandled_data_type(AttrHyph, 2)[0] or AttrHyph) or _coconut.isinstance(p, _coconut.unhandled_data_type(Pseudo, 1)[0] or Pseudo) or _coconut.isinstance(p, _coconut.unhandled_data_type(PseudoFunc, 2)[0] or PseudoFunc) or _coconut.isinstance(p, _coconut.unhandled_data_type(PseudoElem, 1)[0] or PseudoElem):  #279 (line in Coconut source)
                pass  #279 (line in Coconut source)
            else:  #279 (line in Coconut source)
                _coconut.match_must_be_total(p)  #279 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Id, 'Id', 1)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Class, 'Class', 1)  # type: _coconut_matched_fields  #282 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Attr, 'Attr', 1)  # type: _coconut_matched_fields  #283 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, AttrVal, 'AttrVal', 2)  # type: _coconut_matched_fields  #284 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, AttrBegins, 'AttrBegins', 2)  # type: _coconut_matched_fields  #285 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, AttrEnds, 'AttrEnds', 2)  # type: _coconut_matched_fields  #286 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, AttrContains, 'AttrContains', 2)  # type: _coconut_matched_fields  #287 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, AttrSpace, 'AttrSpace', 2)  # type: _coconut_matched_fields  #288 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, AttrHyph, 'AttrHyph', 2)  # type: _coconut_matched_fields  #289 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, Pseudo, 'Pseudo', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, PseudoFunc, 'PseudoFunc', 2)  # type: _coconut_matched_fields  #291 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, PseudoElem, 'PseudoElem', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
        if _coconut.isinstance(p, Id):  #281 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(Id)(p))[0]  #281 (line in Coconut source)
            return "#" + _coconut_case_name_2  #281 (line in Coconut source)
        if _coconut.isinstance(p, Class):  #282 (line in Coconut source)
            _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(Class)(p))[0]  #282 (line in Coconut source)
            return "." + _coconut_case_name_3  #282 (line in Coconut source)
        if _coconut.isinstance(p, Attr):  #283 (line in Coconut source)
            _coconut_case_name_4 = _coconut.data_fields_tuple(_coconut.fields_of(Attr)(p))[0]  #283 (line in Coconut source)
            return f"[{_coconut_case_name_4}]"  #283 (line in Coconut source)
        if _coconut.isinstance(p, AttrVal):  #284 (line in Coconut source)
            _coconut_case_name_5 = _coconut.data_fields_tuple(_coconut.fields_of(AttrVal)(p))[0]  #284 (line in Coconut source)
            _coconut_case_val_0 = _coconut.data_fields_tuple(_coconut.fields_of(AttrVal)(p))[1]  #284 (line in Coconut source)
            return f"[{_coconut_case_name_5}='{_coconut_case_val_0}']"  #284 (line in Coconut source)
        if _coconut.isinstance(p, AttrBegins):  #285 (line in Coconut source)
            _coconut_case_name_6 = _coconut.data_fields_tuple(_coconut.fields_of(AttrBegins)(p))[0]  #285 (line in Coconut source)
            _coconut_case_val_1 = _coconut.data_fields_tuple(_coconut.fields_of(AttrBegins)(p))[1]  #285 (line in Coconut source)
            return f"[{_coconut_case_name_6}^='{_coconut_case_val_1}']"  #285 (line in Coconut source)
        if _coconut.isinstance(p, AttrEnds):  #286 (line in Coconut source)
            _coconut_case_name_7 = _coconut.data_fields_tuple(_coconut.fields_of(AttrEnds)(p))[0]  #286 (line in Coconut source)
            _coconut_case_val_2 = _coconut.data_fields_tuple(_coconut.fields_of(AttrEnds)(p))[1]  #286 (line in Coconut source)
            return f"[{_coconut_case_name_7}$='{_coconut_case_val_2}']"  #286 (line in Coconut source)
        if _coconut.isinstance(p, AttrContains):  #287 (line in Coconut source)
            _coconut_case_name_8 = _coconut.data_fields_tuple(_coconut.fields_of(AttrContains)(p))[0]  #287 (line in Coconut source)
            _coconut_case_val_3 = _coconut.data_fields_tuple(_coconut.fields_of(AttrContains)(p))[1]  #287 (line in Coconut source)
            return f"[{_coconut_case_name_8}*='{_coconut_case_val_3}']"  #287 (line in Coconut source)
        if _coconut.isinstance(p, AttrSpace):  #288 (line in Coconut source)
            _coconut_case_name_9 = _coconut.data_fields_tuple(_coconut.fields_of(AttrSpace)(p))[0]  #288 (line in Coconut source)
            _coconut_case_val_4 = _coconut.data_fields_tuple(_coconut.fields_of(AttrSpace)(p))[1]  #288 (line in Coconut source)
            return f"[{_coconut_case_name_9}~='{_coconut_case_val_4}']"  #288 (line in Coconut source)
        if _coconut.isinstance(p, AttrHyph):  #289 (line in Coconut source)
            _coconut_case_name_10 = _coconut.data_fields_tuple(_coconut.fields_of(AttrHyph)(p))[0]  #289 (line in Coconut source)
            _coconut_case_val_5 = _coconut.data_fields_tuple(_coconut.fields_of(AttrHyph)(p))[1]  #289 (line in Coconut source)
            return f"[{_coconut_case_name_10}|='{_coconut_case_val_5}']"  #289 (line in Coconut source)
        if _coconut.isinstance(p, Pseudo):  #290 (line in Coconut source)
            _coconut_case_name_11 = _coconut.data_fields_tuple(_coconut.fields_of(Pseudo)(p))[0]  #290 (line in Coconut source)
            return ":" + _coconut_case_name_11  #290 (line in Coconut source)
        if _coconut.isinstance(p, PseudoFunc):  #291 (line in Coconut source)
            _coconut_case_name_12 = _coconut.data_fields_tuple(_coconut.fields_of(PseudoFunc)(p))[0]  #291 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(PseudoFunc)(p))[1]  #291 (line in Coconut source)
            return f":{_coconut_case_name_12}({','.join(args)})"  #291 (line in Coconut source)
        if _coconut.isinstance(p, PseudoElem):  #292 (line in Coconut source)
            _coconut_case_name_13 = _coconut.data_fields_tuple(_coconut.fields_of(PseudoElem)(p))[0]  #292 (line in Coconut source)
            return "::" + _coconut_case_name_13  #292 (line in Coconut source)


        raise _coconut.NotImplementedError  #279 (line in Coconut source)
else:  #279 (line in Coconut source)
    @_coconut_match_params('1 p', {"p": 'Predicate', "return": 'str'})  #279 (line in Coconut source)
    def _predicate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #279 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #279 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #279 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #279 (line in Coconut source)
        if not _coconut_match_check_5:  #281 (line in Coconut source)
            if _coconut_match_args_len == 1:  #281 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, Id):  #281 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, Id, 'Id', 1)  # type: _coconut_matched_fields  #281 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #281 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_65[0]  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_5 = True  #281 (line in Coconut source)
            if _coconut_match_check_5:  #281 (line in Coconut source)
                name = _coconut_match_set_name_name  #281 (line in Coconut source)

                return "#" + name  #281 (line in Coconut source)

        if not _coconut_match_check_5:  #282 (line in Coconut source)
            if _coconut_match_args_len == 1:  #282 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #282 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Class):  #282 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Class, 'Class', 1)  # type: _coconut_matched_fields  #282 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #282 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_67[0]  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_5 = True  #282 (line in Coconut source)
            if _coconut_match_check_5:  #282 (line in Coconut source)
                name = _coconut_match_set_name_name  #282 (line in Coconut source)

                return "." + name  #282 (line in Coconut source)

        if not _coconut_match_check_5:  #283 (line in Coconut source)
            if _coconut_match_args_len == 1:  #283 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #283 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, Attr):  #283 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, Attr, 'Attr', 1)  # type: _coconut_matched_fields  #283 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #283 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_69[0]  #283 (line in Coconut source)
                        if not _coconut_match_kwargs:  #283 (line in Coconut source)
                            _coconut_match_check_5 = True  #283 (line in Coconut source)
            if _coconut_match_check_5:  #283 (line in Coconut source)
                name = _coconut_match_set_name_name  #283 (line in Coconut source)

                return f"[{name}]"  #283 (line in Coconut source)

        if not _coconut_match_check_5:  #284 (line in Coconut source)
            if _coconut_match_args_len == 1:  #284 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, AttrVal):  #284 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, AttrVal, 'AttrVal', 2)  # type: _coconut_matched_fields  #284 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #284 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_71[0]  #284 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_71[1]  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_5 = True  #284 (line in Coconut source)
            if _coconut_match_check_5:  #284 (line in Coconut source)
                name = _coconut_match_set_name_name  #284 (line in Coconut source)
                val = _coconut_match_set_name_val  #284 (line in Coconut source)

                return f"[{name}='{val}']"  #284 (line in Coconut source)

        if not _coconut_match_check_5:  #285 (line in Coconut source)
            if _coconut_match_args_len == 1:  #285 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, AttrBegins):  #285 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, AttrBegins, 'AttrBegins', 2)  # type: _coconut_matched_fields  #285 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #285 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_73[0]  #285 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_73[1]  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_5 = True  #285 (line in Coconut source)
            if _coconut_match_check_5:  #285 (line in Coconut source)
                name = _coconut_match_set_name_name  #285 (line in Coconut source)
                val = _coconut_match_set_name_val  #285 (line in Coconut source)

                return f"[{name}^='{val}']"  #285 (line in Coconut source)

        if not _coconut_match_check_5:  #286 (line in Coconut source)
            if _coconut_match_args_len == 1:  #286 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, AttrEnds):  #286 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, AttrEnds, 'AttrEnds', 2)  # type: _coconut_matched_fields  #286 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #286 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_75[0]  #286 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_75[1]  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_5 = True  #286 (line in Coconut source)
            if _coconut_match_check_5:  #286 (line in Coconut source)
                name = _coconut_match_set_name_name  #286 (line in Coconut source)
                val = _coconut_match_set_name_val  #286 (line in Coconut source)

                return f"[{name}$='{val}']"  #286 (line in Coconut source)

        if not _coconut_match_check_5:  #287 (line in Coconut source)
            if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, AttrContains):  #287 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, AttrContains, 'AttrContains', 2)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #287 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_77[0]  #287 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_77[1]  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_5 = True  #287 (line in Coconut source)
            if _coconut_match_check_5:  #287 (line in Coconut source)
                name = _coconut_match_set_name_name  #287 (line in Coconut source)
                val = _coconut_match_set_name_val  #287 (line in Coconut source)

                return f"[{name}*='{val}']"  #287 (line in Coconut source)

        if not _coconut_match_check_5:  #288 (line in Coconut source)
            if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, AttrSpace):  #288 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, AttrSpace, 'AttrSpace', 2)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #288 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_79[0]  #288 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_79[1]  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_5 = True  #288 (line in Coconut source)
            if _coconut_match_check_5:  #288 (line in Coconut source)
                name = _coconut_match_set_name_name  #288 (line in Coconut source)
                val = _coconut_match_set_name_val  #288 (line in Coconut source)

                return f"[{name}~='{val}']"  #288 (line in Coconut source)

        if not _coconut_match_check_5:  #289 (line in Coconut source)
            if _coconut_match_args_len == 1:  #289 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0]  #289 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, AttrHyph):  #289 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, AttrHyph, 'AttrHyph', 2)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #289 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_81[0]  #289 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_81[1]  #289 (line in Coconut source)
                        if not _coconut_match_kwargs:  #289 (line in Coconut source)
                            _coconut_match_check_5 = True  #289 (line in Coconut source)
            if _coconut_match_check_5:  #289 (line in Coconut source)
                name = _coconut_match_set_name_name  #289 (line in Coconut source)
                val = _coconut_match_set_name_val  #289 (line in Coconut source)

                return f"[{name}|='{val}']"  #289 (line in Coconut source)

        if not _coconut_match_check_5:  #290 (line in Coconut source)
            if _coconut_match_args_len == 1:  #290 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0]  #290 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, Pseudo):  #290 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_fields(_coconut_match_temp_82, Pseudo, 'Pseudo', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                    if _coconut_match_temp_83 is not None:  #290 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_83[0]  #290 (line in Coconut source)
                        if not _coconut_match_kwargs:  #290 (line in Coconut source)
                            _coconut_match_check_5 = True  #290 (line in Coconut source)
            if _coconut_match_check_5:  #290 (line in Coconut source)
                name = _coconut_match_set_name_name  #290 (line in Coconut source)

                return ":" + name  #290 (line in Coconut source)

        if not _coconut_match_check_5:  #291 (line in Coconut source)
            if _coconut_match_args_len == 1:  #291 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0]  #291 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_84, PseudoFunc):  #291 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_fields(_coconut_match_temp_84, PseudoFunc, 'PseudoFunc', 2)  # type: _coconut_matched_fields  #291 (line in Coconut source)
                    if _coconut_match_temp_85 is not None:  #291 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_85[0]  #291 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_85[1]  #291 (line in Coconut source)
                        if not _coconut_match_kwargs:  #291 (line in Coconut source)
                            _coconut_match_check_5 = True  #291 (line in Coconut source)
            if _coconut_match_check_5:  #291 (line in Coconut source)
                name = _coconut_match_set_name_name  #291 (line in Coconut source)
                args = _coconut_match_set_name_args  #291 (line in Coconut source)

                return f":{name}({','.join(args)})"  #291 (line in Coconut source)

        if not _coconut_match_check_5:  #292 (line in Coconut source)
            if _coconut_match_args_len == 1:  #292 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0]  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, PseudoElem):  #292 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_fields(_coconut_match_temp_86, PseudoElem, 'PseudoElem', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #292 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_87[0]  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_5 = True  #292 (line in Coconut source)
            if _coconut_match_check_5:  #292 (line in Coconut source)
                name = _coconut_match_set_name_name  #292 (line in Coconut source)

                return "::" + name  #292 (line in Coconut source)



        if _coconut_match_check_5 is False:  #279 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _predicate', _coconut_match_args, _coconut_match_kwargs)  #279 (line in Coconut source)




__all__ = [  #295 (line in Coconut source)
    "Config",  #296 (line in Coconut source)
    "pretty",  #297 (line in Coconut source)
    "compact",  #298 (line in Coconut source)
    "htmlInline",  #299 (line in Coconut source)
    "render",  #300 (line in Coconut source)
    "renderWith",  #301 (line in Coconut source)
    "putCss",  #302 (line in Coconut source)
    "renderSelector",  #303 (line in Coconut source)
    "renderRefinement",  #304 (line in Coconut source)
    "withBanner"]  #305 (line in Coconut source)

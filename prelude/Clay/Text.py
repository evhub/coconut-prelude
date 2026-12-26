#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6dab7f14

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Text.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Text (from the clay package): how text looks.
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



from prelude.Clay.Background import Side  #5 (line in Coconut source)
from prelude.Clay.Border import Stroke  #6 (line in Coconut source)
from prelude.Clay.Color import Colored  #7 (line in Coconut source)
from prelude.Clay.Property import _call  #8 (line in Coconut source)
from prelude.Clay.Property import Literal  #8 (line in Coconut source)
from prelude.Clay.Property import noCommas  #8 (line in Coconut source)
from prelude.Clay.Property import quote  #8 (line in Coconut source)
from prelude.Clay.Property import value  #8 (line in Coconut source)
from prelude.Clay.Property import Value  #8 (line in Coconut source)
from prelude.Clay.Size import _length  #9 (line in Coconut source)
from prelude.Clay.Size import Length  #9 (line in Coconut source)
from prelude.Clay.Stylesheet import Css  #10 (line in Coconut source)
from prelude.Clay.Stylesheet import key  #10 (line in Coconut source)

#: letterSpacing :: Size a -> Css
letterSpacing: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "letter-spacing"), 0, False))  #13 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #13 (line in Coconut source)

#: wordSpacing :: Size a -> Css
wordSpacing: _coconut.typing.Callable[[Length], Css] = _coconut_base_compose(_length, (_coconut_partial(key, "word-spacing"), 0, False))  #16 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #16 (line in Coconut source)


class TextRendering(Value):  #19 (line in Coconut source)
    """
    newtype TextRendering = TextRendering Value
    -- it can be auto, inherit too
    """  #23 (line in Coconut source)


#: optimizeSpeed, optimizeLegibility, geometricPrecision :: TextRendering
optimizeSpeed: TextRendering = TextRendering("optimizeSpeed")  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)
optimizeLegibility: TextRendering = TextRendering("optimizeLegibility")  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)
geometricPrecision: TextRendering = TextRendering("geometricPrecision")  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)

#: textRendering :: TextRendering -> Css
textRendering: _coconut.typing.Callable[[TextRendering], Css] = _coconut_partial(key, "text-rendering")  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def textShadow(x: Length, y: Length, w: Length, c: Colored) -> Css:  #35 (line in Coconut source)
    """
    textShadow :: Size a -> Size a -> Size a -> Color -> Css
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(key)("text-shadow", _length(x), _length(y), _length(w), c)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textShadow)  #35 (line in Coconut source)


class TextIndent(Value):  #42 (line in Coconut source)
    """
    newtype TextIndent = TextIndent Value
    -- it can be inherit, initial, unset too
    """  #46 (line in Coconut source)


#: textIndent :: TextIndent -> Css
textIndent: _coconut.typing.Callable[[TextIndent], Css] = _coconut_partial(key, "text-indent")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


class TextDirection(Value):  #53 (line in Coconut source)
    """
    newtype TextDirection = TextDirection Value
    -- it can be normal, inherit too
    """  #57 (line in Coconut source)


#: ltr :: TextDirection
ltr: TextDirection = TextDirection("ltr")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)

#: rtl :: TextDirection
rtl: TextDirection = TextDirection("rtl")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)

#: direction :: TextDirection -> Css
direction: _coconut.typing.Callable[[TextDirection], Css] = _coconut_partial(key, "direction")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


class TextAlign(Value):  #70 (line in Coconut source)
    """
    newtype TextAlign = TextAlign Value
    -- it can be normal, inherit, center too
    """  #74 (line in Coconut source)


#: justify, matchParent, start, end :: TextAlign
justify: TextAlign = TextAlign("justify")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
matchParent: TextAlign = TextAlign("match-parent")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
start: TextAlign = TextAlign("start")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
end: TextAlign = TextAlign("end")  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)

#: textAlign :: TextAlign -> Css
textAlign: _coconut.typing.Callable[[TextAlign], Css] = _coconut_partial(key, "text-align")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)

#: textAlignLast :: TextAlign -> Css
textAlignLast: _coconut.typing.Callable[[TextAlign], Css] = _coconut_partial(key, "text-align-last")  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)


class WhiteSpace(Value):  #90 (line in Coconut source)
    """
    newtype WhiteSpace = WhiteSpace Value
    -- it can be normal, inherit too
    """  #94 (line in Coconut source)


#: whiteSpace :: WhiteSpace -> Css
whiteSpace: _coconut.typing.Callable[[WhiteSpace], Css] = _coconut_partial(key, "white-space")  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)

#: pre, nowrap, preWrap, preLine :: WhiteSpace
pre: WhiteSpace = WhiteSpace("pre")  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)
nowrap: WhiteSpace = WhiteSpace("nowrap")  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)
preWrap: WhiteSpace = WhiteSpace("pre-wrap")  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)
preLine: WhiteSpace = WhiteSpace("pre-line")  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


class TextDecoration(Value):  #107 (line in Coconut source)
    """
    newtype TextDecoration = TextDecoration Value
    -- it can be none, inherit too
    """  #111 (line in Coconut source)


#: underline, overline, lineThrough, blink :: TextDecoration
underline: TextDecoration = TextDecoration("underline")  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)
overline: TextDecoration = TextDecoration("overline")  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)
lineThrough: TextDecoration = TextDecoration("line-through")  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)
blink: TextDecoration = TextDecoration("blink")  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)

#: textDecorationLine :: TextDecoration -> Css
textDecorationLine: _coconut.typing.Callable[[TextDecoration], Css] = _coconut_partial(key, "text-decoration-line")  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)

#: textDecorationColor :: Color -> Css
textDecorationColor: _coconut.typing.Callable[[Colored], Css] = _coconut_partial(key, "text-decoration-color")  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)

#: textDecoration :: TextDecoration -> Css
textDecoration: _coconut.typing.Callable[[TextDecoration], Css] = _coconut_partial(key, "text-decoration")  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)

#: textDecorationStyle :: Stroke -> Css
textDecorationStyle: _coconut.typing.Callable[[Stroke], Css] = _coconut_partial(key, "text-decoration-style")  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)


class TextTransform(Value):  #133 (line in Coconut source)
    """
    newtype TextTransform = TextTransform Value
    -- it can be none, inherit too
    """  #137 (line in Coconut source)


#: capitalize, uppercase, lowercase, fullWidth :: TextTransform
capitalize: TextTransform = TextTransform("capitalize")  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)
uppercase: TextTransform = TextTransform("uppercase")  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)
lowercase: TextTransform = TextTransform("lowercase")  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)
fullWidth: TextTransform = TextTransform("full-width")  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)

#: textTransform :: TextTransform -> Css
textTransform: _coconut.typing.Callable[[TextTransform], Css] = _coconut_partial(key, "text-transform")  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)


class WordBreak(Value):  #150 (line in Coconut source)
    """
    newtype WordBreak = WordBreak Value
    -- it can be inherit, initial, unset, normal too
    """  #154 (line in Coconut source)


#: breakAll, keepAll :: WordBreak
breakAll: WordBreak = WordBreak("break-all")  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)
keepAll: WordBreak = WordBreak("keep-all")  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)

#: wordBreak :: WordBreak -> Css
wordBreak: _coconut.typing.Callable[[WordBreak], Css] = _coconut_partial(key, "word-break")  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


class OverflowWrap(Value):  #165 (line in Coconut source)
    """
    newtype OverflowWrap = OverflowWrap Value
    -- it can be inherit, initial, unset, normal too
    """  #169 (line in Coconut source)


#: breakWord :: OverflowWrap
breakWord: OverflowWrap = OverflowWrap("break-word")  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)

#: overflowWrap, wordWrap :: OverflowWrap -> Css
wordWrap: _coconut.typing.Callable[[OverflowWrap], Css] = _coconut_partial(key, "word-wrap")  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)
overflowWrap: _coconut.typing.Callable[[OverflowWrap], Css] = _coconut_partial(key, "overflow-wrap")  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)


class TextOverflow(Value):  #180 (line in Coconut source)
    """
    newtype TextOverflow = TextOverflow Value
    -- it can be none, inherit, initial too
    """  #184 (line in Coconut source)


#: overflowClip, overflowEllipsis :: TextOverflow
overflowClip: TextOverflow = TextOverflow("clip")  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)
overflowEllipsis: TextOverflow = TextOverflow("ellipsis")  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)

#: textOverflow :: TextOverflow -> Css
textOverflow: _coconut.typing.Callable[[TextOverflow], Css] = _coconut_partial(key, "text-overflow")  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)


class Hyphens(Value):  #195 (line in Coconut source)
    """
    newtype Hyphens = Hyphens Value
    -- it can be none, auto, initial, inherit, unset too
    """  #199 (line in Coconut source)


#: hyphens :: Hyphens -> Css
hyphens: _coconut.typing.Callable[[Hyphens], Css] = _coconut_partial(key, "hyphens")  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)

#: manual :: Hyphens
manual: Hyphens = Hyphens("manual")  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)


class HyphenateCharacter(Value):  #209 (line in Coconut source)
    """
    newtype HyphenateCharacter = HyphenateCharacter Value
    -- it can be auto, initial, inherit, unset too
    """  #213 (line in Coconut source)


class HyphenateLimit(Value):  #216 (line in Coconut source)
    """
    newtype HyphenateLimit = HyphenateLimit Value
    -- it can be auto, initial, inherit, unset too
    """  #220 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def hyphenateLimitChars(  #223 (line in Coconut source)
    word: _coconut.typing.Union[HyphenateLimit, int],  #224 (line in Coconut source)
    before: _coconut.typing.Union[HyphenateLimit, int],  #225 (line in Coconut source)
    after: _coconut.typing.Union[HyphenateLimit, int]  #226 (line in Coconut source)
    ) -> Css:  #227 (line in Coconut source)
    """
    hyphenateLimitChars :: HyphenateLimit -> HyphenateLimit -> HyphenateLimit -> Css
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(key)("hyphenate-limit-chars", word, before, after)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyphenateLimitChars)  #223 (line in Coconut source)


class Content(Value):  #234 (line in Coconut source)
    """
    newtype Content = Content Value
    -- it can be none, normal, inherit, initial too
    """  #238 (line in Coconut source)


def attrContent(a: str) -> Content:  #241 (line in Coconut source)
    """
    attrContent :: Text -> Content
    """  #244 (line in Coconut source)
    return Content(_call("attr", a).unValue)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attrContent)  #241 (line in Coconut source)


def uriContent(u: str) -> Content:  #248 (line in Coconut source)
    """
    uriContent :: Text -> Content
    """  #251 (line in Coconut source)
    return Content(_call("uri", Literal(u)).unValue)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uriContent)  #248 (line in Coconut source)


def urlContent(u: str) -> Content:  #255 (line in Coconut source)
    """
    urlContent :: Text -> Content
    """  #258 (line in Coconut source)
    return Content(_call("url", Literal(u)).unValue)  #259 (line in Coconut source)


#: openQuote, closeQuote, noOpenQuote, noCloseQuote :: Content
if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlContent)  #255 (line in Coconut source)


openQuote: Content = Content("open-quote")  #263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #263 (line in Coconut source)
closeQuote: Content = Content("close-quote")  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)
noOpenQuote: Content = Content("no-open-quote")  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)
noCloseQuote: Content = Content("no-close-quote")  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #266 (line in Coconut source)

#: content :: Content -> Css
content: _coconut.typing.Callable[[Content], Css] = _coconut_partial(key, "content")  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)


def indent(size: Length) -> TextIndent:  #272 (line in Coconut source)
    """
    indent :: Size a -> TextIndent
    """  #275 (line in Coconut source)
    return TextIndent(value(_length(size)).unValue)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indent)  #272 (line in Coconut source)


def eachLine(x: TextIndent) -> TextIndent:  #279 (line in Coconut source)
    """
    eachLine :: TextIndent -> TextIndent
    """  #282 (line in Coconut source)
    return TextIndent(noCommas((x, "each-line")).unValue)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eachLine)  #279 (line in Coconut source)


def hanging(x: TextIndent) -> TextIndent:  #286 (line in Coconut source)
    """
    hanging :: TextIndent -> TextIndent
    """  #289 (line in Coconut source)
    return TextIndent(noCommas((x, "hanging")).unValue)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hanging)  #286 (line in Coconut source)


def alignSide(side: Side) -> TextAlign:  #293 (line in Coconut source)
    """
    alignSide :: Side -> TextAlign
    """  #296 (line in Coconut source)
    return TextAlign(value(side).unValue)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignSide)  #293 (line in Coconut source)


def alignString(char: str) -> TextAlign:  #300 (line in Coconut source)
    """
    alignString :: Char -> TextAlign
    """  #303 (line in Coconut source)
    return TextAlign(quote(char))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignString)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def hyphenateCharacter(char: _coconut.typing.Union[HyphenateCharacter, str]) -> Css:  #307 (line in Coconut source)
    """
    hyphenateCharacter :: HyphenateCharacter -> Css
    -- a str, or auto
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(key)("hyphenate-character", Literal(char) if (isinstance)(char, str) else char)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyphenateCharacter)  #307 (line in Coconut source)


def stringContent(s: str) -> Content:  #315 (line in Coconut source)
    """
    stringContent :: Text -> Content
    """  #318 (line in Coconut source)
    return Content(quote(s))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringContent)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def contents(xs: _coconut.typing.Sequence[Content]) -> Css:  #322 (line in Coconut source)
    """
    contents :: [Content] -> Css
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(key)("content", noCommas(xs))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contents)  #322 (line in Coconut source)


__all__ = [  #329 (line in Coconut source)
    "letterSpacing",  #330 (line in Coconut source)
    "wordSpacing",  #331 (line in Coconut source)
    "optimizeSpeed",  #332 (line in Coconut source)
    "optimizeLegibility",  #333 (line in Coconut source)
    "geometricPrecision",  #334 (line in Coconut source)
    "textRendering",  #335 (line in Coconut source)
    "textIndent",  #336 (line in Coconut source)
    "ltr",  #337 (line in Coconut source)
    "rtl",  #338 (line in Coconut source)
    "direction",  #339 (line in Coconut source)
    "justify",  #340 (line in Coconut source)
    "matchParent",  #341 (line in Coconut source)
    "start",  #342 (line in Coconut source)
    "end",  #343 (line in Coconut source)
    "textAlign",  #344 (line in Coconut source)
    "textAlignLast",  #345 (line in Coconut source)
    "whiteSpace",  #346 (line in Coconut source)
    "pre",  #347 (line in Coconut source)
    "nowrap",  #348 (line in Coconut source)
    "preWrap",  #349 (line in Coconut source)
    "preLine",  #350 (line in Coconut source)
    "underline",  #351 (line in Coconut source)
    "overline",  #352 (line in Coconut source)
    "lineThrough",  #353 (line in Coconut source)
    "blink",  #354 (line in Coconut source)
    "textDecorationLine",  #355 (line in Coconut source)
    "textDecorationColor",  #356 (line in Coconut source)
    "textDecoration",  #357 (line in Coconut source)
    "textDecorationStyle",  #358 (line in Coconut source)
    "capitalize",  #359 (line in Coconut source)
    "uppercase",  #360 (line in Coconut source)
    "lowercase",  #361 (line in Coconut source)
    "fullWidth",  #362 (line in Coconut source)
    "textTransform",  #363 (line in Coconut source)
    "breakAll",  #364 (line in Coconut source)
    "keepAll",  #365 (line in Coconut source)
    "wordBreak",  #366 (line in Coconut source)
    "breakWord",  #367 (line in Coconut source)
    "wordWrap",  #368 (line in Coconut source)
    "overflowWrap",  #369 (line in Coconut source)
    "overflowClip",  #370 (line in Coconut source)
    "overflowEllipsis",  #371 (line in Coconut source)
    "textOverflow",  #372 (line in Coconut source)
    "hyphens",  #373 (line in Coconut source)
    "manual",  #374 (line in Coconut source)
    "openQuote",  #375 (line in Coconut source)
    "closeQuote",  #376 (line in Coconut source)
    "noOpenQuote",  #377 (line in Coconut source)
    "noCloseQuote",  #378 (line in Coconut source)
    "content",  #379 (line in Coconut source)
    "TextRendering",  #380 (line in Coconut source)
    "textShadow",  #381 (line in Coconut source)
    "TextIndent",  #382 (line in Coconut source)
    "TextDirection",  #383 (line in Coconut source)
    "TextAlign",  #384 (line in Coconut source)
    "WhiteSpace",  #385 (line in Coconut source)
    "TextDecoration",  #386 (line in Coconut source)
    "TextTransform",  #387 (line in Coconut source)
    "WordBreak",  #388 (line in Coconut source)
    "OverflowWrap",  #389 (line in Coconut source)
    "TextOverflow",  #390 (line in Coconut source)
    "Hyphens",  #391 (line in Coconut source)
    "HyphenateCharacter",  #392 (line in Coconut source)
    "HyphenateLimit",  #393 (line in Coconut source)
    "hyphenateLimitChars",  #394 (line in Coconut source)
    "Content",  #395 (line in Coconut source)
    "attrContent",  #396 (line in Coconut source)
    "uriContent",  #397 (line in Coconut source)
    "urlContent",  #398 (line in Coconut source)
    "indent",  #399 (line in Coconut source)
    "eachLine",  #400 (line in Coconut source)
    "hanging",  #401 (line in Coconut source)
    "alignSide",  #402 (line in Coconut source)
    "alignString",  #403 (line in Coconut source)
    "hyphenateCharacter",  #404 (line in Coconut source)
    "stringContent",  #405 (line in Coconut source)
    "contents"]  #406 (line in Coconut source)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa85079d1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/Math.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.Math: TeX's math, "$x^2$" in a line or "$$x^2$$" on its own.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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

from prelude.base.classes import mconcat  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.instances import instance  #9 (line in Coconut source)
from prelude.base.instances import noInstance  #9 (line in Coconut source)
from prelude.base.instances import overloaded  #9 (line in Coconut source)
from prelude.Commonmark.Html import Html  #10 (line in Coconut source)
from prelude.Commonmark.Html import addAttribute  #10 (line in Coconut source)
from prelude.Commonmark.Html import htmlInline  #10 (line in Coconut source)
from prelude.Commonmark.Html import htmlRaw  #10 (line in Coconut source)
from prelude.Commonmark.Html import htmlText  #10 (line in Coconut source)
from prelude.Commonmark.Inlines import InlineParser  #11 (line in Coconut source)
from prelude.Commonmark.Inlines import getOutput  #11 (line in Coconut source)
from prelude.Commonmark.Inlines import startsWith  #11 (line in Coconut source)
from prelude.Commonmark.Inlines import withAttributes  #11 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import untokenize  #18 (line in Coconut source)
from prelude.Commonmark.TokParsers import anyTok  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import restOfLine  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import whitespace  #19 (line in Coconut source)
from prelude.Text.Parsec import lazy  #27 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #27 (line in Coconut source)
from prelude.Text.Parsec import option  #27 (line in Coconut source)
from prelude.Text.Parsec import try_  #27 (line in Coconut source)


@overloaded  #30 (line in Coconut source)
@_coconut_tco  #31 (line in Coconut source)
def inlineMath(tp: T.Any, text: str) -> T.Any:  #31 (line in Coconut source)
    """
    inlineMath :: HasMath a => Text -> a
    -- first, it's given the type of the result, which implements this with a
    --  static method __inlineMath__
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasMath", tp)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inlineMath)  #30 (line in Coconut source)


@overloaded  #40 (line in Coconut source)
@_coconut_tco  #41 (line in Coconut source)
def displayMath(tp: T.Any, text: str) -> T.Any:  #41 (line in Coconut source)
    """
    displayMath :: HasMath a => Text -> a
    -- first, it's given the type of the result, which implements this with a
    --  static method __displayMath__
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasMath", tp)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayMath)  #40 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _math(kind: str, opening: str, text: str, closing: str) -> Html:  #50 (line in Coconut source)
    return _coconut_tail_call_of(addAttribute)(  #51 (line in Coconut source)
        ("class", "math " + kind),  #52 (line in Coconut source)
        htmlInline(  #53 (line in Coconut source)
            "span", mconcat([htmlRaw(opening), htmlText(text), htmlRaw(closing)])))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_math)  #50 (line in Coconut source)


@instance(Html)  #59 (line in Coconut source)
class _HtmlMath():  #60 (line in Coconut source)
    @staticmethod  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def __inlineMath__(text: str) -> Html:  #62 (line in Coconut source)
        return _coconut_tail_call_of(_math)("inline", "\\(", text, "\\)")  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __displayMath__(text: str) -> Html:  #65 (line in Coconut source)
        return _coconut_tail_call_of(_math)("display", "\\[", text, "\\]")  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #65 (line in Coconut source)

@lazy  #68 (line in Coconut source)
@do  #69 (line in Coconut source)
async def _parse_math() -> InlineParser[T.Any]:  #70 (line in Coconut source)
    await symbol("$")  #71 (line in Coconut source)
    display = await option(False, symbol("$").__fmap__(const(True)))  #72 (line in Coconut source)
    if not display:  #73 (line in Coconut source)
        await notFollowedBy(whitespace)  #74 (line in Coconut source)
    contents = untokenize(await try_(_dollars(display, 0, ())))  #75 (line in Coconut source)
    output = await getOutput  #76 (line in Coconut source)
    if display:  #77 (line in Coconut source)
        return pure(displayMath(output, contents))  #78 (line in Coconut source)
    await guard_(contents and contents[-1] not in " \t\r\n")  #79 (line in Coconut source)
    # ("$5 and $6" are only prices)
    await notFollowedBy(satisfyWord(lambda word: word[0].isdigit()))  #81 (line in Coconut source)
    return pure(inlineMath(output, contents))  #82 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_math)  #68 (line in Coconut source)


@do  #85 (line in Coconut source)
async def _dollars(display: bool, depth: int, done: T.Any) -> InlineParser[T.List[Tok]]:  #86 (line in Coconut source)
    """The rest of the math, inside this many braces. (done has its tokens so far, with the last first.)"""  #87 (line in Coconut source)
    # (something that nobody would write)
    await guard_(depth <= 1000)  #89 (line in Coconut source)
    tok = await anyTok  #90 (line in Coconut source)
    c = tok.tokContents  #91 (line in Coconut source)
    if c == "$" and depth == 0:  #92 (line in Coconut source)
        if not display or await option(False, symbol("$").__fmap__(const(True))):  #93 (line in Coconut source)
            return pure([*unfold(lambda rest: rest or None, done),][::-1])  #94 (line in Coconut source)
    if c == "\\":  #95 (line in Coconut source)
        escaped = await anyTok  #96 (line in Coconut source)
        return _dollars(display, depth, (escaped, (tok, done)))  #97 (line in Coconut source)
    if c == "%":  #98 (line in Coconut source)
        comment = await restOfLine  #99 (line in Coconut source)
        return _dollars(  #100 (line in Coconut source)
            display, depth, reduce(lambda rest, t: (t, rest), comment, (tok, done)))  #101 (line in Coconut source)
    if c == "}":  #103 (line in Coconut source)
        await guard_(depth > 0)  #104 (line in Coconut source)
    return _dollars(display, depth + (c == "{") - (c == "}"), (tok, done))  #105 (line in Coconut source)


#: parseMath :: (Monad m, HasMath a) => InlineParser m a

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dollars)  #85 (line in Coconut source)


parseMath: InlineParser[T.Any] = try_(_parse_math)  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)

#: mathSpec :: (Monad m, IsBlock il bl, IsInline il, HasMath il) => SyntaxSpec m il bl
mathSpec = SyntaxSpec(  #112 (line in Coconut source)
    syntaxInlineParsers=[startsWith([Symbol("$"),], withAttributes(parseMath)),])  #113 (line in Coconut source)


__all__ = [  #117 (line in Coconut source)
    "inlineMath",  #118 (line in Coconut source)
    "displayMath",  #119 (line in Coconut source)
    "parseMath",  #120 (line in Coconut source)
    "mathSpec"]  #121 (line in Coconut source)

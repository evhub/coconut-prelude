#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1be8fc8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/Emoji.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.Emoji: ":smile:", with the names of Text.Emoji.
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

from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.instances import instance  #9 (line in Coconut source)
from prelude.base.instances import noInstance  #9 (line in Coconut source)
from prelude.base.instances import overloaded  #9 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.Commonmark.Html import Html  #11 (line in Coconut source)
from prelude.Commonmark.Html import addAttribute  #11 (line in Coconut source)
from prelude.Commonmark.Html import htmlInline  #11 (line in Coconut source)
from prelude.Commonmark.Html import htmlText  #11 (line in Coconut source)
from prelude.Commonmark.Inlines import InlineParser  #12 (line in Coconut source)
from prelude.Commonmark.Inlines import getOutput  #12 (line in Coconut source)
from prelude.Commonmark.Inlines import startsWith  #12 (line in Coconut source)
from prelude.Commonmark.Inlines import withAttributes  #12 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #19 (line in Coconut source)
from prelude.Commonmark.Tokens import WordChars  #19 (line in Coconut source)
from prelude.Commonmark.Tokens import untokenize  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #20 (line in Coconut source)
from prelude.Commonmark.TokParsers import takeWhileTok  #20 (line in Coconut source)
from prelude.Text.Emoji import emojiFromAlias  #21 (line in Coconut source)
from prelude.Text.Parsec import lazy  #22 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #22 (line in Coconut source)
from prelude.Text.Parsec import try_  #22 (line in Coconut source)


@overloaded  #25 (line in Coconut source)
@_coconut_tco  #26 (line in Coconut source)
def emoji(tp: T.Any, name: str, text: str) -> T.Any:  #26 (line in Coconut source)
    """
    emoji :: HasEmoji a => Text -> Text -> a
    -- from its name, and the emoji itself. First, it's given the type of the
    --  result, which implements this with a static method __emoji__
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasEmoji", tp)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emoji)  #25 (line in Coconut source)


@instance(Html)  #35 (line in Coconut source)
class _HtmlEmoji():  #36 (line in Coconut source)
    @staticmethod  #37 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def __emoji__(name: str, text: str) -> Html:  #38 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(  #39 (line in Coconut source)
            ("class", "emoji"),  #40 (line in Coconut source)
            addAttribute(("data-emoji", name), htmlInline("span", htmlText(text))))  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #39 (line in Coconut source)

@lazy  #45 (line in Coconut source)
@do  #46 (line in Coconut source)
async def _parse_emoji() -> InlineParser[T.Any]:  #47 (line in Coconut source)
    await symbol(":")  #48 (line in Coconut source)
    toks = await takeWhileTok(  #49 (line in Coconut source)
        lambda tok: (isinstance)(tok.tokType, WordChars) or tok.tokContents in ("_", "+", "-"))  #50 (line in Coconut source)
    await symbol(":")  #52 (line in Coconut source)
    output = await getOutput  #53 (line in Coconut source)
    name = untokenize(toks)  #54 (line in Coconut source)
    return maybe(  #55 (line in Coconut source)
        parserFail("emoji not found"),  #56 (line in Coconut source)
        lambda found: pure(emoji(output, name, found)),  #57 (line in Coconut source)
        emojiFromAlias(name))  #58 (line in Coconut source)


#: parseEmoji :: (Monad m, HasEmoji a) => InlineParser m a

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_emoji)  #45 (line in Coconut source)


parseEmoji: InlineParser[T.Any] = try_(_parse_emoji)  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)

#: emojiSpec :: (Monad m, IsBlock il bl, IsInline il, HasEmoji il) => SyntaxSpec m il bl
emojiSpec = SyntaxSpec(  #66 (line in Coconut source)
    syntaxInlineParsers=[startsWith([Symbol(":"),], withAttributes(parseEmoji)),])  #67 (line in Coconut source)


__all__ = [  #71 (line in Coconut source)
    "emoji",  #72 (line in Coconut source)
    "parseEmoji",  #73 (line in Coconut source)
    "emojiSpec"]  #74 (line in Coconut source)

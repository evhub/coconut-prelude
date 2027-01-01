#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14a2e49f

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/Autolink.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.Autolink: links without any syntax: "https://…",
"www.…", and e-mail addresses.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.Commonmark.Inlines import InlineParser  #11 (line in Coconut source)
from prelude.Commonmark.Inlines import getOutput  #11 (line in Coconut source)
from prelude.Commonmark.Inlines import getPrecedingTokType  #11 (line in Coconut source)
from prelude.Commonmark.Inlines import startsWith  #11 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #17 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import Spaces  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import TokType  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import WordChars  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import posLT  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import untokenize  #18 (line in Coconut source)
from prelude.Commonmark.TokParsers import anyTok  #28 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #28 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyTok  #28 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #28 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #28 (line in Coconut source)
from prelude.Commonmark.TokParsers import takeWhileTok  #28 (line in Coconut source)
from prelude.Commonmark.TokParsers import whitespace  #28 (line in Coconut source)
from prelude.Commonmark.TokParsers import withRaw  #28 (line in Coconut source)
from prelude.Commonmark.Types import link  #38 (line in Coconut source)
from prelude.Commonmark.Types import str_  #38 (line in Coconut source)
from prelude.Text.Parsec import choice  #39 (line in Coconut source)
from prelude.Text.Parsec import eof  #39 (line in Coconut source)
from prelude.Text.Parsec import getInput  #39 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #39 (line in Coconut source)
from prelude.Text.Parsec import lazy  #39 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #39 (line in Coconut source)
from prelude.Text.Parsec import many1  #39 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #39 (line in Coconut source)
from prelude.Text.Parsec import option  #39 (line in Coconut source)
from prelude.Text.Parsec import optional  #39 (line in Coconut source)
from prelude.Text.Parsec import skipMany1  #39 (line in Coconut source)
from prelude.Text.Parsec import try_  #39 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    def _can_be_before(kind: TokType) -> bool:  #55 (line in Coconut source)
        """Whether a link can come after a token of this kind."""  #55 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, WordChars, 'WordChars', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        if _coconut.isinstance(kind, Symbol):  #58 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(Symbol)(kind))[0]  #58 (line in Coconut source)
            return c in "(*_~["  #58 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(WordChars, _coconut.typing.cast(WordChars, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_0):  #59 (line in Coconut source)
            return False  #59 (line in Coconut source)
        return True  #60 (line in Coconut source)


else:  #55 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'TokType', "return": 'bool'})  #55 (line in Coconut source)
    def _can_be_before(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """Whether a link can come after a token of this kind."""  #55 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not _coconut_match_check_0:  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Symbol if TYPE_CHECKING or _coconut_type(Symbol) is _coconut_type else _coconut_checkable(Symbol)):  #58 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_1[0]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #58 (line in Coconut source)
                        _coconut_match_check_0 = None  #58 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Symbol, 'Symbol', 1, ())  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                c = _coconut_match_set_name_c  #58 (line in Coconut source)

                return c in "(*_~["  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, WordChars if TYPE_CHECKING or _coconut_type(WordChars) is _coconut_type else _coconut_checkable(WordChars)):  #59 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, WordChars, 'WordChars', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #59 (line in Coconut source)
                        _coconut_match_check_0 = None  #59 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, WordChars, 'WordChars', 0, ())  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)

                return False  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)

                return True  #60 (line in Coconut source)



        if not _coconut_match_check_0:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _can_be_before', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #55 (line in Coconut source)




_preceded: InlineParser[Unit] = getPrecedingTokType.__bind__(  #63 (line in Coconut source)
    lambda kind: guard_(maybe(True, _can_be_before, kind)))  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


def _is_in_domain(tok: Tok) -> bool:  #68 (line in Coconut source)
    return ((isinstance)(tok.tokType, WordChars) or tok.tokContents in ("-", "_"))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in_domain)  #68 (line in Coconut source)


@lazy  #73 (line in Coconut source)
@do  #74 (line in Coconut source)
@_coconut_lazy_annotated  #75 (line in Coconut source)
async def _domain_part() -> InlineParser[Unit]:  #75 (line in Coconut source)
    toks = await takeWhileTok(_is_in_domain)  #76 (line in Coconut source)
    return guard_(toks and (isinstance)(toks[-1].tokType, WordChars))  #77 (line in Coconut source)



_domain: InlineParser[T.Any] = _domain_part.__bind__(  #80 (line in Coconut source)
    lambda _: skipMany1(try_(symbol(".").__bind__(lambda _: _domain_part))))  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)

_trailing: InlineParser[Tok] = satisfyTok(  #84 (line in Coconut source)
    lambda tok: tok.tokContents in tuple("!\"')*,.:;?_~<"))  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)

_link_end: InlineParser[T.Any] = try_(option([], many1(_trailing)).__bind__(  #88 (line in Coconut source)
    lambda _: whitespace.__fmap__(const(())).__alt__(eof)))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


@do  #93 (line in Coconut source)
@_coconut_lazy_annotated  #94 (line in Coconut source)
async def _path(parens: int, brackets: int) -> InlineParser[Unit]:  #94 (line in Coconut source)
    """The rest of a link, inside this many parentheses and brackets."""  #95 (line in Coconut source)
    found = await option(None, lookAhead(anyTok))  #96 (line in Coconut source)
    if found is None or (isinstance)(found.tokType, (Spaces, LineEnd)):  #97 (line in Coconut source)
        return pure(())  #98 (line in Coconut source)
    c = found.tokContents if (isinstance)(found.tokType, Symbol) else ""  #99 (line in Coconut source)
    if c == "<" or c == ")" and not parens or c == "]" and not brackets:  #100 (line in Coconut source)
        return pure(())  #101 (line in Coconut source)
    if c == "&":  #102 (line in Coconut source)
        # (an entity at the end isn't part of it)
        entity = (  #104 (line in Coconut source)
            satisfyWord(const(True)).__bind__(lambda _: symbol(";")).__bind__(lambda _: _link_end))  #105 (line in Coconut source)
        return optional(  #107 (line in Coconut source)
            try_(  #108 (line in Coconut source)
                symbol("&")  #109 (line in Coconut source)
                .__bind__(lambda _: notFollowedBy(try_(entity)))  #110 (line in Coconut source)
                .__bind__(lambda _: _path(parens, brackets))))  #111 (line in Coconut source)
    if c and c in "!\"'*,.:;?_~":  #114 (line in Coconut source)
        return optional(try_(_punctuation(parens, brackets)))  #115 (line in Coconut source)
    await anyTok  #116 (line in Coconut source)
    return _path(parens + (c == "(") - (c == ")"), brackets + (c == "[") - (c == "]"))  #117 (line in Coconut source)



@do  #120 (line in Coconut source)
@_coconut_lazy_annotated  #121 (line in Coconut source)
async def _punctuation(parens: int, brackets: int) -> InlineParser[Unit]:  #121 (line in Coconut source)
    """Punctuation, if the link goes on after it."""  #122 (line in Coconut source)
    await skipMany1(_trailing)  #123 (line in Coconut source)
    pos = await getPosition  #124 (line in Coconut source)
    await _path(parens, brackets)  #125 (line in Coconut source)
    end = await getPosition  #126 (line in Coconut source)
    return guard_(posLT(pos, end))  #127 (line in Coconut source)



@lazy  #130 (line in Coconut source)
@do  #131 (line in Coconut source)
@_coconut_lazy_annotated  #132 (line in Coconut source)
async def _www() -> InlineParser[str]:  #132 (line in Coconut source)
    await _preceded  #133 (line in Coconut source)
    await lookAhead(satisfyWord((_coconut_complex_partial(_coconut.operator.eq, {1: "www"}, 2, ()))))  #134 (line in Coconut source)
    await _domain  #135 (line in Coconut source)
    await _path(0, 0)  #136 (line in Coconut source)
    return pure("http://")  #137 (line in Coconut source)



@lazy  #140 (line in Coconut source)
@do  #141 (line in Coconut source)
@_coconut_lazy_annotated  #142 (line in Coconut source)
async def _url() -> InlineParser[str]:  #142 (line in Coconut source)
    await _preceded  #143 (line in Coconut source)
    await satisfyWord((_coconut_complex_partial(_coconut_in, {1: ("http", "https", "ftp")}, 2, ())))  #144 (line in Coconut source)
    await symbol(":")  #145 (line in Coconut source)
    await symbol("/")  #146 (line in Coconut source)
    await symbol("/")  #147 (line in Coconut source)
    await _domain  #148 (line in Coconut source)
    await _path(0, 0)  #149 (line in Coconut source)
    return pure("")  #150 (line in Coconut source)



def _is_in_name(tok: Tok) -> bool:  #153 (line in Coconut source)
    return ((isinstance)(tok.tokType, WordChars) or tok.tokContents in (".", "-", "_", "+"))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in_name)  #153 (line in Coconut source)


@lazy  #158 (line in Coconut source)
@do  #159 (line in Coconut source)
@_coconut_lazy_annotated  #160 (line in Coconut source)
async def _email() -> InlineParser[str]:  #160 (line in Coconut source)
    await guard_(await takeWhileTok(_is_in_name))  #161 (line in Coconut source)
    await symbol("@")  #162 (line in Coconut source)
    await _domain  #163 (line in Coconut source)
    return pure("mailto:")  #164 (line in Coconut source)



@lazy  #167 (line in Coconut source)
@do  #168 (line in Coconut source)
@_coconut_lazy_annotated  #169 (line in Coconut source)
async def _parse_autolink() -> InlineParser[T.Any]:  #169 (line in Coconut source)
    toks = T.cast(T.List[Tok], await getInput)  #170 (line in Coconut source)
    # (a quick check, since any word could be the start of one)
    after_name = next(dropwhile(_is_in_name, toks), None)  #172 (line in Coconut source)
    await guard_(toks and (  #173 (line in Coconut source)
        toks[0].tokContents in ("www", "http", "https", "ftp")  #174 (line in Coconut source)
        or after_name is not None  #175 (line in Coconut source)
        and after_name.tokContents == "@"))  #176 (line in Coconut source)
    prefix, found = await withRaw(choice([try_(_www), try_(_url), try_(_email)]))  #178 (line in Coconut source)
    output = await getOutput  #179 (line in Coconut source)
    text = untokenize(found)  #180 (line in Coconut source)
    return pure(link(prefix + text, "", str_(output, text)))  #181 (line in Coconut source)


#: autolinkSpec :: (Monad m, IsBlock il bl, IsInline il) => SyntaxSpec m il bl

autolinkSpec = SyntaxSpec(syntaxInlineParsers=[  #185 (line in Coconut source)
    startsWith(  #186 (line in Coconut source)
        [WordChars(), Symbol("."), Symbol("-"), Symbol("_"), Symbol("+")],  #187 (line in Coconut source)
        _parse_autolink),])  #188 (line in Coconut source)


__all__ = [  #193 (line in Coconut source)
    "autolinkSpec",]  #194 (line in Coconut source)

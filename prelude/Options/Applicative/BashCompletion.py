#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8039a367

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Options/Applicative/BashCompletion.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Options.Applicative.BashCompletion: completion for bash, zsh, and fish.

Every program that uses execParser has these hidden options: running it with
--bash-completion-script PATH (or --zsh-completion-script, or
--fish-completion-script) and its own path prints a script for the shell to
load, which asks the program for completions with the others.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import shlex as _shlex  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.classes import ap  #13 (line in Coconut source)
from prelude.base.classes import alt  #13 (line in Coconut source)
from prelude.base.foldable import concat  #14 (line in Coconut source)
from prelude.base.foldable import sequenceA  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.Control.Applicative import many  #17 (line in Coconut source)
from prelude.Data.List import unlines  #18 (line in Coconut source)
from prelude.util import curried  #19 (line in Coconut source)
from prelude.Options.Applicative.Builder import option  #20 (line in Coconut source)
from prelude.Options.Applicative.Builder import strOption  #20 (line in Coconut source)
from prelude.Options.Applicative.Builder import flag  #20 (line in Coconut source)
from prelude.Options.Applicative.Builder import auto  #20 (line in Coconut source)
from prelude.Options.Applicative.Builder import long  #20 (line in Coconut source)
from prelude.Options.Applicative.Builder import internal  #20 (line in Coconut source)
from prelude.Options.Applicative.Builder import value  #20 (line in Coconut source)
from prelude.Options.Applicative.Common import mapParser  #21 (line in Coconut source)
from prelude.Options.Applicative.Common import runParserInfo  #21 (line in Coconut source)
from prelude.Options.Applicative.Common import CompletesArg  #21 (line in Coconut source)
from prelude.Options.Applicative.Common import CompletesOptions  #21 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import Chunk  #22 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import isEmpty  #22 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import extractChunk  #22 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import Doc  #23 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import prettyString  #23 (line in Coconut source)
from prelude.Options.Applicative.Types import Option  #24 (line in Coconut source)
from prelude.Options.Applicative.Types import optionNames  #24 (line in Coconut source)
from prelude.Options.Applicative.Types import ArgReader  #24 (line in Coconut source)
from prelude.Options.Applicative.Types import CmdReader  #24 (line in Coconut source)
from prelude.Options.Applicative.Types import AllPositionals  #24 (line in Coconut source)
from prelude.Options.Applicative.Types import CompletionResult  #24 (line in Coconut source)
from prelude.Options.Applicative.Types import Parser  #24 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserInfo  #24 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserPrefs  #24 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _hidden(name: str) -> T.Any:  #37 (line in Coconut source)
    return _coconut_tail_call_of(long(name).__mappend__)(internal)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hidden)  #37 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def bashCompletionParser(parser_info: ParserInfo, prefs: ParserPrefs) -> Parser[CompletionResult]:  #40 (line in Coconut source)
    """
    bashCompletionParser :: ParserInfo a -> ParserPrefs -> Parser CompletionResult
    -- the options that a shell gets completions with
    """  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def _coconut_where_answer_0(enriched: bool, opt_len: int, cmd_len: int, words: T.List[str], index: int) -> CompletionResult:  #48 (line in Coconut source)
        return _coconut_tail_call_of(CompletionResult)(  #49 (line in Coconut source)
            lambda _:  #50 (line in Coconut source)
            (fmap)(unlines,  #52 (line in Coconut source)
            bashCompletionQuery(  #50 (line in Coconut source)
                parser_info, prefs, (opt_len, cmd_len) if enriched else None, words, index)))  #51 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_answer_0, None, lambda: {"bool": lambda: bool, "int": lambda: int, "T": lambda: T, "str": lambda: str, "CompletionResult": lambda: CompletionResult})  #48 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def _coconut_where_script_0(shell: str, make: _coconut.typing.Callable[[str, str], str]) -> Parser[CompletionResult]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(  #55 (line in Coconut source)
            lambda prog: CompletionResult(lambda progn: IO.__pure__(make(prog, progn))),  #56 (line in Coconut source)
            strOption(_hidden(f"{shell}-completion-script")))  #57 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_script_0, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Parser": lambda: Parser, "CompletionResult": lambda: CompletionResult})  #55 (line in Coconut source)


    _coconut_where_query_0 = (  #60 (line in Coconut source)
        (ap)(  #66 (line in Coconut source)
        (ap)(  #65 (line in Coconut source)
        (ap)(  #64 (line in Coconut source)
        (ap)(  #63 (line in Coconut source)
        (ap)(  #62 (line in Coconut source)
        pure(curried(_coconut_where_answer_0)),  #61 (line in Coconut source)
        flag(False, True, _hidden("bash-completion-enriched"))),  #62 (line in Coconut source)
        option(auto, _hidden("bash-completion-option-desc-length").__mappend__(value(40)))),  #63 (line in Coconut source)
        option(auto, _hidden("bash-completion-command-desc-length").__mappend__(value(40)))),  #64 (line in Coconut source)
        many(strOption(_hidden("bash-completion-word")))),  #65 (line in Coconut source)
        option(auto, _hidden("bash-completion-index"))))  #66 (line in Coconut source)


    return _coconut_tail_call_of((alt))((alt)((alt)(_coconut_where_query_0, _coconut_where_script_0("bash", bashCompletionScript)), _coconut_where_script_0("fish", fishCompletionScript)), _coconut_where_script_0(  #45 (line in Coconut source)
        "zsh", zshCompletionScript))  #46 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bashCompletionParser)  #40 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def isCompletionRequest(args: _coconut.typing.Sequence[str]) -> bool:  #70 (line in Coconut source)
    """Whether args are from a shell that wants completions."""  #71 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        return bool(args) and args[0].startswith(("--bash-completion-", "--fish-completion-", "--zsh-completion-"))  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        _coconut_tail_operand_0 = bool(args)  #72 (line in Coconut source)
        if not _coconut_tail_operand_0:  #72 (line in Coconut source)
            return _coconut_tail_operand_0  #72 (line in Coconut source)
        return _coconut_tail_call_of(args[0].startswith)(("--bash-completion-", "--fish-completion-", "--zsh-completion-"))  #72 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCompletionRequest)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def bashCompletionQuery(  #75 (line in Coconut source)
    parser_info: ParserInfo, prefs: ParserPrefs, richness: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])], words: _coconut.typing.Sequence[str], index: int  #76 (line in Coconut source)
    ) -> IO[T.List[str]]:  #77 (line in Coconut source)
    """
    bashCompletionQuery :: ParserInfo a -> ParserPrefs -> Richness -> [String] -> Int -> String -> IO [String]
    -- the completions of words[index] (where words[0] is the program).
    --  richness is how long the descriptions of options and commands (after a
    --  tab) can be, or None to leave them out.
    """  #83 (line in Coconut source)
    word = words[index] if index < len(words) else ""  #84 (line in Coconut source)
    _coconut_case_match_to_0 = runParserInfo(prefs, parser_info, words[1:index], completing=True)  #85 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #86 (line in Coconut source)
        _coconut_match_set_name_completer = _coconut_sentinel  #86 (line in Coconut source)
        completer = _coconut_sentinel  #86 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #86 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #86 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #86 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, CompletesArg):  #86 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, CompletesArg, 'CompletesArg', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #86 (line in Coconut source)
                    _coconut_match_set_name_completer = _coconut_match_temp_2[0]  #86 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #86 (line in Coconut source)
    if _coconut_case_match_check_0:  #86 (line in Coconut source)
        completer = _coconut_match_set_name_completer  #86 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #86 (line in Coconut source)
        return _coconut_tail_call_of(completer.runCompleter)(word)  #86 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #87 (line in Coconut source)
        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #87 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_sentinel  #87 (line in Coconut source)
            _coconut_match_set_name_policy = _coconut_sentinel  #87 (line in Coconut source)
            p = _coconut_sentinel  #87 (line in Coconut source)
            policy = _coconut_sentinel  #87 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #87 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #87 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, CompletesOptions):  #87 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, CompletesOptions, 'CompletesOptions', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_5[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_policy = _coconut_match_temp_5[1]  #87 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #87 (line in Coconut source)
        if _coconut_case_match_check_0:  #87 (line in Coconut source)
            p = _coconut_match_set_name_p  #87 (line in Coconut source)
            policy = _coconut_match_set_name_policy  #87 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #87 (line in Coconut source)
            return _coconut_tail_call_of(_run_all)(  #87 (line in Coconut source)
                mapParser(  #88 (line in Coconut source)
                    lambda unreachable, o: _completions(richness, word, unreachable, (isinstance)(policy, AllPositionals), o), p))  #89 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)([])  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bashCompletionQuery)  #75 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _run_all(actions: T.List[IO[T.List[str]]]) -> IO[T.List[str]]:  #95 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_base_compose(concat, (list, 0, False)), sequenceA(actions))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_all)  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _completions(richness: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])], word: str, unreachable: bool, no_options: bool, o: Option) -> IO[T.List[str]]:  #98 (line in Coconut source)
    """What word could be completed to with an option."""  #99 (line in Coconut source)
    _coconut_case_match_to_1 = o.optMain  #100 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #101 (line in Coconut source)
    if TYPE_CHECKING:  #101 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #101 (line in Coconut source)
        _coconut_match_set_name_completer = _coconut_sentinel  #101 (line in Coconut source)
        completer = _coconut_sentinel  #101 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, ArgReader):  #101 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, ArgReader, 'ArgReader', 2)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #101 (line in Coconut source)
            _coconut_match_set_name_completer = _coconut_match_temp_6[1]  #101 (line in Coconut source)
            _coconut_case_match_check_1 = True  #101 (line in Coconut source)
    if _coconut_case_match_check_1:  #101 (line in Coconut source)
        completer = _coconut_match_set_name_completer  #101 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #101 (line in Coconut source)
        if unreachable:  #101 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)([])  #101 (line in Coconut source)
        return _coconut_tail_call_of(completer.runCompleter)(word)  #101 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #102 (line in Coconut source)
            _coconut_match_set_name_commands = _coconut_sentinel  #102 (line in Coconut source)
            commands = _coconut_sentinel  #102 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, CmdReader):  #102 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, CmdReader, 'CmdReader', 2)  # type: _coconut_matched_fields  #102 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #102 (line in Coconut source)
                _coconut_match_set_name_commands = _coconut_match_temp_7[1]  #102 (line in Coconut source)
                _coconut_case_match_check_1 = True  #102 (line in Coconut source)
        if _coconut_case_match_check_1:  #102 (line in Coconut source)
            commands = _coconut_match_set_name_commands  #102 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #102 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)([  #102 (line in Coconut source)
                _described(name, sub.infoProgDesc, richness and richness[1])  #103 (line in Coconut source)
                for name, sub in commands  #104 (line in Coconut source)
                if not unreachable and name.startswith(word)])  #105 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)([  #107 (line in Coconut source)
        _described(name, o.optProps.propHelp, richness and richness[0])  #108 (line in Coconut source)
        for name in optionNames(o)  #109 (line in Coconut source)
        if not no_options and name.startswith(word)])  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_completions)  #98 (line in Coconut source)


def _described(name: str, desc: Chunk[Doc], length: _coconut.typing.Optional[int]) -> str:  #114 (line in Coconut source)
    """A completion, with the first line of its description after a tab."""  #115 (line in Coconut source)
    _coconut_where_first_0, *_coconut_where_more_0 = prettyString(1.0, (0 if length is None else length), extractChunk(desc)).splitlines() or ["",]  #117 (line in Coconut source)


    return name if length is None or isEmpty(desc) else f"{name}\t{_coconut_where_first_0}{'...' if _coconut_where_more_0 else ''}"  #116 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #114 (line in Coconut source)


_bash_script = """\
_@NAME@()
{
    local arg
    local IFS=$'\\n'
    local -a request=(--bash-completion-index "$COMP_CWORD")

    for arg in "${COMP_WORDS[@]}"; do
        request+=(--bash-completion-word "$arg")
    done

    COMPREPLY=( $(@PROG@ "${request[@]}") )
}

complete -o filenames -F _@NAME@ @NAME@
"""  #135 (line in Coconut source)

_fish_script = """\
function _@NAME@
    set -l words (commandline --tokenize --current-process)
    set -l before (commandline --tokenize --cut-at-cursor --current-process)
    set -l request --bash-completion-enriched --bash-completion-index (count $before)
    for arg in $words
        set request $request --bash-completion-word $arg
    end
    for completion in (@PROG@ $request)
        if test -d $completion
            echo -E "$completion/"
        else
            echo -E "$completion"
        end
    end
end

complete --no-files --command @NAME@ --arguments '(_@NAME@)'
"""  #155 (line in Coconut source)

_zsh_script = """\
#compdef @NAME@

local arg completion
local -a request completions parts desc

request=(--bash-completion-enriched --bash-completion-index $((CURRENT - 1)))
for arg in "${words[@]}"; do
    request+=(--bash-completion-word "$arg")
done

completions=("${(@f)$(@PROG@ "${request[@]}")}")

for completion in $completions; do
    # what's after a tab is the description
    parts=("${(@s:\t:)completion}")
    if [[ -z $parts[2] ]]; then
        compadd -f -- "$completion"
    elif [[ $completion == -* ]]; then
        desc=("$parts[1] ($parts[2])")
        compadd -d desc -- "$parts[1]"
    else
        desc=("${(r:19:)parts[1]} -- $parts[2]")
        compadd -l -d desc -- "$parts[1]"
    fi
done
"""  #183 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _script(template: str, prog: str, progn: str) -> str:  #186 (line in Coconut source)
    return _coconut_tail_call_of(template.replace("@PROG@", _shlex.quote(prog)).replace)("@NAME@", progn)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_script)  #186 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def bashCompletionScript(prog: str, progn: str) -> str:  #190 (line in Coconut source)
    """
    bashCompletionScript :: String -> String -> String
    -- for prog, the path of a program, and progn, its name
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(_script)(_bash_script, prog, progn)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bashCompletionScript)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def fishCompletionScript(prog: str, progn: str) -> str:  #198 (line in Coconut source)
    """
    fishCompletionScript :: String -> String -> String
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(_script)(_fish_script, prog, progn)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fishCompletionScript)  #198 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def zshCompletionScript(prog: str, progn: str) -> str:  #205 (line in Coconut source)
    """
    zshCompletionScript :: String -> String -> String
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_script)(_zsh_script, prog, progn)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zshCompletionScript)  #205 (line in Coconut source)


__all__ = [  #212 (line in Coconut source)
    "bashCompletionParser",  #213 (line in Coconut source)
    "isCompletionRequest",  #214 (line in Coconut source)
    "bashCompletionQuery",  #215 (line in Coconut source)
    "bashCompletionScript",  #216 (line in Coconut source)
    "fishCompletionScript",  #217 (line in Coconut source)
    "zshCompletionScript"]  #218 (line in Coconut source)

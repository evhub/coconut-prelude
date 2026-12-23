#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff03da13

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Options/Applicative/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Options.Applicative.Extra: running parsers, and what they show if they fail.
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



import sys as _sys  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.classes import apFlipped  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Options.Applicative.BashCompletion import bashCompletionParser  #11 (line in Coconut source)
from prelude.Options.Applicative.BashCompletion import isCompletionRequest  #11 (line in Coconut source)
from prelude.Options.Applicative.Builder import Mod  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import long  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import short  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import help  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import hidden  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import noGlobal  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import value  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import metavar  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import noArgError  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import option  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import infoOption  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import subparser  #12 (line in Coconut source)
from prelude.Options.Applicative.Builder import defaultPrefs  #12 (line in Coconut source)
from prelude.Options.Applicative.Common import mapParser  #27 (line in Coconut source)
from prelude.Options.Applicative.Common import runParserInfo  #27 (line in Coconut source)
from prelude.Options.Applicative.Common import commandContext  #27 (line in Coconut source)
from prelude.Options.Applicative.Common import Failed  #27 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import Chunk  #28 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import noChunk  #28 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import stringChunk  #28 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import vcatChunks  #28 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import _coconut_op_U3c_U3c_U2b_U3e_U3e  #28 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import descriptionHelp  #35 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import errorHelp  #35 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import footerHelp  #35 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import headerHelp  #35 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import missingDesc  #35 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import parserGlobals  #35 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import parserHelp  #35 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import parserUsage  #35 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import suggestionsHelp  #35 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import usageHelp  #35 (line in Coconut source)
from prelude.Options.Applicative.Help.Levenshtein import editDistance  #47 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import Doc  #48 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import above  #48 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import indent  #48 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import pretty  #48 (line in Coconut source)
from prelude.Options.Applicative.Types import ParseError  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import ErrorMsg  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import InfoMsg  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import ShowHelpText  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import UnknownError  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import MissingError  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import ExpectsArgError  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import UnexpectedError  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import CmdStart  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import readerAsk  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import readerAbort  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import Option  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import optionNames  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import CmdReader  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import Parser  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import Mult  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserInfo  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserPrefs  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import Context  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserHelp  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import renderHelp  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserFailure  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserResult  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import Success  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import Failure  #49 (line in Coconut source)
from prelude.Options.Applicative.Types import CompletionInvoked  #49 (line in Coconut source)
from prelude.System.Environment import getArgs  #77 (line in Coconut source)
from prelude.System.Environment import getProgName  #77 (line in Coconut source)
from prelude.System.Exit import ExitCode  #78 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #78 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #78 (line in Coconut source)
from prelude.System.Exit import exitWith  #78 (line in Coconut source)


# Common options:


@_coconut_tco  #84 (line in Coconut source)
def helperWith(mod: Mod) -> Parser[_coconut.typing.Callable[[T.Any], T.Any]]:  #84 (line in Coconut source)
    """
    helperWith :: Mod OptionFields (a -> a) -> Parser (a -> a)
    -- helper, with your own names and help
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(option)(  #89 (line in Coconut source)
        readerAsk.__bind__(lambda name: readerAbort(ShowHelpText(Just(name)))),  #90 (line in Coconut source)
        mconcat([value(ident), metavar(""), noGlobal, noArgError(ShowHelpText(nothing)), hidden, mod]))  #91 (line in Coconut source)


#: helper :: Parser (a -> a)
#: -- --help and -h, which print the help text (or with --help COMMAND, that
#: --  command's) and exit (use p <**> helper)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(helperWith)  #84 (line in Coconut source)


helper: Parser[_coconut.typing.Callable[[T.Any], T.Any]] = helperWith(mconcat([long("help"), short("h"), help("Show this help text")]))  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def hsubparser(mod: Mod) -> Parser[T.Any]:  #101 (line in Coconut source)
    """
    hsubparser :: Mod CommandFields a -> Parser a
    -- subparser, with --help added to each command
    """  #105 (line in Coconut source)
    _coconut_where_helped_0 = tuple(  #107 (line in Coconut source)
        ((name, sub._replace(infoParser=(apFlipped)(sub.infoParser, helper))) for name, sub in mod.commands))  #108 (line in Coconut source)


    return _coconut_tail_call_of(subparser)(mod._replace(commands=_coconut_where_helped_0))  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsubparser)  #101 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def simpleVersioner(version: str) -> Parser[_coconut.typing.Callable[[T.Any], T.Any]]:  #112 (line in Coconut source)
    """
    simpleVersioner :: String -> Parser (a -> a)
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(infoOption)(version, mconcat([long("version"), help("Show version information"), hidden]))  #116 (line in Coconut source)


# Failures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleVersioner)  #112 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _did_you_mean(arg: str, p: Parser) -> Chunk[Doc]:  #122 (line in Coconut source)
    """The options and commands of p that are almost arg."""  #123 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def _coconut_where_names_0(unreachable: bool, o: Option) -> _coconut.typing.Iterable[str]:  #124 (line in Coconut source)
        if not (isinstance)(o.optMain, CmdReader):  #126 (line in Coconut source)
            return _coconut_tail_call_of(optionNames)(o)  #126 (line in Coconut source)
        return [] if unreachable else map(_coconut.operator.itemgetter((0)), o.optMain.commands)  #127 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_names_0, None, lambda: {"bool": lambda: bool, "Option": lambda: Option, "_coconut": lambda: _coconut, "str": lambda: str})  #125 (line in Coconut source)


    _coconut_where_typed_0 = arg.partition("=")[0] if arg.startswith("--") else arg  #131 (line in Coconut source)
    _coconut_where_close_0 = [name for name in dict.fromkeys(flatten(mapParser(_coconut_where_names_0, p))) if editDistance(name, _coconut_where_typed_0) < 3]  #132 (line in Coconut source)
    _coconut_where_prose_0 = "Did you mean this?" if len(_coconut_where_close_0) < 2 else "Did you mean one of these?"  #133 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda doc: (above)(pretty(_coconut_where_prose_0), indent(4, doc)), vcatChunks(map(stringChunk, _coconut_where_close_0)))  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_did_you_mean)  #122 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def _suggestions(err: ParseError) -> Chunk[Doc]:  #136 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, UnexpectedError, 'UnexpectedError', 2)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        if _coconut.isinstance(err, UnexpectedError):  #138 (line in Coconut source)
            arg = _coconut.fields_of(UnexpectedError)(err)[0]  #138 (line in Coconut source)
            p = _coconut.fields_of(UnexpectedError)(err)[1]  #138 (line in Coconut source)
            return _did_you_mean(arg, p)  #138 (line in Coconut source)
        return noChunk  #139 (line in Coconut source)


else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('1 err', {"err": 'ParseError', "return": 'Chunk[Doc]'})  #137 (line in Coconut source)
    def _suggestions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
        if not _coconut_match_check_0:  #138 (line in Coconut source)
            if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, UnexpectedError):  #138 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, UnexpectedError, 'UnexpectedError', 2)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #138 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_1[0]  #138 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_1[1]  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_match_check_0:  #138 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #138 (line in Coconut source)
                p = _coconut_match_set_name_p  #138 (line in Coconut source)

                return _coconut_tail_call_of(_did_you_mean)(arg, p)  #138 (line in Coconut source)

        if not _coconut_match_check_0:  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)

                return noChunk  #139 (line in Coconut source)



        if _coconut_match_check_0 is False:  #136 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _suggestions:', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)




if TYPE_CHECKING:  #142 (line in Coconut source)
    def _shows_help(prefs: ParserPrefs, err: ParseError) -> bool:  #142 (line in Coconut source)
        """Whether an error comes with the whole help text."""  #142 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, ShowHelpText, 'ShowHelpText', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, InfoMsg, 'InfoMsg', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, CmdStart, 'CmdStart', 0)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        if _coconut.isinstance(err, ShowHelpText):  #145 (line in Coconut source)
            return True  #145 (line in Coconut source)
        if _coconut.isinstance(err, InfoMsg):  #146 (line in Coconut source)
            return False  #146 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(CmdStart, _coconut.typing.cast(CmdStart, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #147 (line in Coconut source)
        if _coconut.isinstance(err, MissingError) and _coconut.bool():  #147 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(MissingError)(err)[0]  #147 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #147 (line in Coconut source)
            if prefs.prefShowHelpOnEmpty:  #147 (line in Coconut source)
                return True  #147 (line in Coconut source)
        return prefs.prefShowHelpOnError  #148 (line in Coconut source)


else:  #142 (line in Coconut source)
    @_coconut_match_params('2 prefs, err', {"prefs": 'ParserPrefs', "err": 'ParseError', "return": 'bool'})  #142 (line in Coconut source)
    def _shows_help(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
        """Whether an error comes with the whole help text."""  #142 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        if not _coconut_match_check_1:  #145 (line in Coconut source)
            if _coconut_match_args_len == 2:  #145 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ShowHelpText):  #145 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ShowHelpText, 'ShowHelpText', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)

                return True  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            if _coconut_match_args_len == 2:  #146 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, InfoMsg):  #146 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, InfoMsg, 'InfoMsg', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)

                return False  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #147 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, MissingError):  #147 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #147 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #147 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, CmdStart):  #147 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, CmdStart, 'CmdStart', 0)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #147 (line in Coconut source)
                                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                                    _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #147 (line in Coconut source)
                if prefs.prefShowHelpOnEmpty:  #147 (line in Coconut source)

                    return True  #147 (line in Coconut source)
                else:  #147 (line in Coconut source)
                    _coconut_match_check_1 = False  #147 (line in Coconut source)

        if not _coconut_match_check_1:  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  #148 (line in Coconut source)
                    _coconut_match_check_1 = True  #148 (line in Coconut source)
            if _coconut_match_check_1:  #148 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #148 (line in Coconut source)

                return prefs.prefShowHelpOnError  #148 (line in Coconut source)



        if _coconut_match_check_1 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shows_help:', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




if TYPE_CHECKING:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def _message(prefs: ParserPrefs, err: ParseError) -> Chunk[Doc]:  #151 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, ErrorMsg, 'ErrorMsg', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, InfoMsg, 'InfoMsg', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, CmdStart, 'CmdStart', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ExpectsArgError, 'ExpectsArgError', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, UnexpectedError, 'UnexpectedError', 2)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, ShowHelpText, 'ShowHelpText', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, UnknownError, 'UnknownError', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        if (_coconut.isinstance(err, ErrorMsg) or _coconut.isinstance(err, InfoMsg)):  #153 (line in Coconut source)
            msg = _coconut_sentinel  #153 (line in Coconut source)
            return stringChunk(msg)  #153 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(CmdStart, _coconut.typing.cast(CmdStart, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #154 (line in Coconut source)
        if _coconut.isinstance(err, MissingError) and _coconut.bool():  #154 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(MissingError)(err)[0]  #154 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #154 (line in Coconut source)
            if prefs.prefShowHelpOnEmpty:  #154 (line in Coconut source)
                return noChunk  #154 (line in Coconut source)
        if _coconut.isinstance(err, MissingError):  #155 (line in Coconut source)
            p = _coconut.fields_of(MissingError)(err)[1]  #155 (line in Coconut source)
            return (_coconut_op_U3c_U3c_U2b_U3e_U3e)(stringChunk("Missing:"), missingDesc(prefs, p))  #155 (line in Coconut source)
        if _coconut.isinstance(err, ExpectsArgError):  #156 (line in Coconut source)
            name = _coconut_sentinel  #156 (line in Coconut source)
            return stringChunk(f"The option `{name}` expects an argument.")  #156 (line in Coconut source)
        if _coconut.isinstance(err, UnexpectedError):  #157 (line in Coconut source)
            arg = _coconut_sentinel  #157 (line in Coconut source)
            return stringChunk(f"Invalid {'option' if arg.startswith('-') else 'argument'} `{arg}'")  #158 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(UnknownError, _coconut.typing.cast(UnknownError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #159 (line in Coconut source)
        if (_coconut.isinstance(err, ShowHelpText) or _coconut.is_instance(err, _coconut_case_instance_2)):  #159 (line in Coconut source)
            return noChunk  #159 (line in Coconut source)


        raise _coconut.NotImplementedError  #151 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(prefs: ParserPrefs, err: ParseError) -> None:  #151 (line in Coconut source)
        if _coconut.isinstance(err, _coconut.unhandled_data_type(ErrorMsg, 1)[0] or ErrorMsg) or _coconut.isinstance(err, _coconut.unhandled_data_type(InfoMsg, 1)[0] or InfoMsg) or _coconut.isinstance(err, _coconut.unhandled_data_type(MissingError, 2)[0] or MissingError) or _coconut.isinstance(err, _coconut.unhandled_data_type(ExpectsArgError, 1)[0] or ExpectsArgError) or _coconut.isinstance(err, _coconut.unhandled_data_type(UnexpectedError, 2)[0] or UnexpectedError) or _coconut.isinstance(err, _coconut.unhandled_data_type(ShowHelpText, 1)[0] or ShowHelpText) or _coconut.isinstance(err, _coconut.unhandled_data_type(UnknownError, 0)[0] or UnknownError):  #151 (line in Coconut source)
            pass  #151 (line in Coconut source)
        else:  #151 (line in Coconut source)
            _coconut.match_must_be_total(err)  #151 (line in Coconut source)

else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('2 prefs, err', {"prefs": 'ParserPrefs', "err": 'ParseError', "return": 'Chunk[Doc]'})  #152 (line in Coconut source)
    def _message(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        if not _coconut_match_check_2:  #153 (line in Coconut source)
            if _coconut_match_args_len == 2:  #153 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_2 = True  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)
                _coconut_match_check_2 = False  #153 (line in Coconut source)
                if not _coconut_match_check_2:  #153 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, ErrorMsg):  #153 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ErrorMsg, 'ErrorMsg', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #153 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_11[0]  #153 (line in Coconut source)
                            _coconut_match_check_2 = True  #153 (line in Coconut source)
                    if _coconut_match_check_2:  #153 (line in Coconut source)
                        msg = _coconut_match_set_name_msg  #153 (line in Coconut source)

                if not _coconut_match_check_2:  #153 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_10  #153 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, InfoMsg):  #153 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, InfoMsg, 'InfoMsg', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #153 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_13[0]  #153 (line in Coconut source)
                            _coconut_match_check_2 = True  #153 (line in Coconut source)
                    if _coconut_match_check_2:  #153 (line in Coconut source)
                        msg = _coconut_match_set_name_msg  #153 (line in Coconut source)


            if _coconut_match_check_2:  #153 (line in Coconut source)

                return _coconut_tail_call_of(stringChunk)(msg)  #153 (line in Coconut source)

        if not _coconut_match_check_2:  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, MissingError):  #154 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #154 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[0]  #154 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, CmdStart):  #154 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, CmdStart, 'CmdStart', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #154 (line in Coconut source)
                                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                                    _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #154 (line in Coconut source)
                if prefs.prefShowHelpOnEmpty:  #154 (line in Coconut source)

                    return noChunk  #154 (line in Coconut source)
                else:  #154 (line in Coconut source)
                    _coconut_match_check_2 = False  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, MissingError):  #155 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_19[1]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #155 (line in Coconut source)
                p = _coconut_match_set_name_p  #155 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3c_U2b_U3e_U3e))(stringChunk("Missing:"), missingDesc(prefs, p))  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            if _coconut_match_args_len == 2:  #156 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, ExpectsArgError):  #156 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, ExpectsArgError, 'ExpectsArgError', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_21[0]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                name = _coconut_match_set_name_name  #156 (line in Coconut source)

                return _coconut_tail_call_of(stringChunk)(f"The option `{name}` expects an argument.")  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            if _coconut_match_args_len == 2:  #157 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, UnexpectedError):  #157 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, UnexpectedError, 'UnexpectedError', 2)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_23[0]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #157 (line in Coconut source)

                return _coconut_tail_call_of(stringChunk)(f"Invalid {'option' if arg.startswith('-') else 'argument'} `{arg}'")  #158 (line in Coconut source)

        if not _coconut_match_check_2:  #159 (line in Coconut source)
            if _coconut_match_args_len == 2:  #159 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)
                _coconut_match_check_2 = False  #159 (line in Coconut source)
                if not _coconut_match_check_2:  #159 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, ShowHelpText):  #159 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, ShowHelpText, 'ShowHelpText', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #159 (line in Coconut source)
                            _coconut_match_check_2 = True  #159 (line in Coconut source)

                if not _coconut_match_check_2:  #159 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24  #159 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, UnknownError):  #159 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, UnknownError, 'UnknownError', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #159 (line in Coconut source)
                            _coconut_match_check_2 = True  #159 (line in Coconut source)


            if _coconut_match_check_2:  #159 (line in Coconut source)

                return noChunk  #159 (line in Coconut source)



        if _coconut_match_check_2 is False:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _message:', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)




@_coconut_tco  #162 (line in Coconut source)
def parserFailure(  #162 (line in Coconut source)
    prefs: ParserPrefs, parser_info: ParserInfo, err: ParseError, contexts: _coconut.typing.Sequence[Context]  #163 (line in Coconut source)
    ) -> ParserFailure[ParserHelp]:  #164 (line in Coconut source)
    """
    parserFailure :: ParserPrefs -> ParserInfo a -> ParseError -> [Context] -> ParserFailure ParserHelp
    -- what to show for an error in a command (contexts has the commands that
    --  it's in, innermost first). For example, this shows the help text:
    --  handleParseResult(Failure(parserFailure(prefs, info, ShowHelpText(nothing), [])))
    """  #170 (line in Coconut source)
    _coconut_where_outer_0 = contexts[0].info if contexts else parser_info  #172 (line in Coconut source)
    _coconut_where_asked_0 = (  #173 (line in Coconut source)
        commandContext(_coconut_where_outer_0, err.command.x)  #174 (line in Coconut source)
        if (isinstance)(err, ShowHelpText) and (isinstance)(err.command, Just) else ())  #175 (line in Coconut source)
    _coconut_where_inside_0 = _coconut_where_asked_0 + tuple(contexts)  #177 (line in Coconut source)
    _coconut_where_current_0 = _coconut_where_inside_0[0].info if _coconut_where_inside_0 else parser_info  #178 (line in Coconut source)
    _coconut_where_code_0 = ExitSuccess() if (isinstance)(err, (ShowHelpText, InfoMsg)) else ExitFailure(parser_info.infoFailureCode)  #179 (line in Coconut source)
    _coconut_where_parents_0 = [ctx.info.infoParser for ctx in _coconut_where_inside_0[1:]] + [parser_info.infoParser,] if _coconut_where_inside_0 else []  #180 (line in Coconut source)

    @_coconut_tco  #182 (line in Coconut source)
    def _coconut_where_shown_0(progn: str) -> ParserHelp:  #182 (line in Coconut source)
        return _coconut_tail_call_of(mconcat)([  #182 (line in Coconut source)
            ParserHelp(),  #183 (line in Coconut source)
            _coconut_where_around_0 if _shows_help(prefs, err) and _coconut_where_current_0.infoFullDesc else ParserHelp(),  #184 (line in Coconut source)
            ParserHelp() if (isinstance)(err, InfoMsg) else _coconut_where_usage_0(progn),  #185 (line in Coconut source)
            suggestionsHelp(_suggestions(err)),  #186 (line in Coconut source)
            parserGlobals(prefs, reduce(Mult, _coconut_where_parents_0)) if prefs.prefHelpShowGlobal and _coconut_where_parents_0 else ParserHelp(),  #187 (line in Coconut source)
            errorHelp(_message(prefs, err))])  #188 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_shown_0, None, lambda: {"str": lambda: str, "ParserHelp": lambda: ParserHelp})  #182 (line in Coconut source)


    _coconut_where_around_0 = mconcat([  #191 (line in Coconut source)
        headerHelp(_coconut_where_current_0.infoHeader),  #192 (line in Coconut source)
        footerHelp(_coconut_where_current_0.infoFooter),  #193 (line in Coconut source)
        parserHelp(prefs, _coconut_where_current_0.infoParser)])  #194 (line in Coconut source)

    @_coconut_tco  #197 (line in Coconut source)
    def _coconut_where_usage_0(progn: str) -> ParserHelp:  #197 (line in Coconut source)
        _coconut_where_names_1 = [ctx.name for ctx in _coconut_where_inside_0][::-1]  #201 (line in Coconut source)


        return _coconut_tail_call_of(usageHelp(  #198 (line in Coconut source)
            Chunk(Just(parserUsage(prefs, _coconut_where_current_0.infoParser, " ".join([progn, *_coconut_where_names_1]))))  #199 (line in Coconut source)
            ).__mappend__)(descriptionHelp(_coconut_where_current_0.infoProgDesc if _coconut_where_current_0.infoFullDesc else noChunk))  #200 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_usage_0, None, lambda: {"str": lambda: str, "ParserHelp": lambda: ParserHelp})  #197 (line in Coconut source)


    return _coconut_tail_call_of(ParserFailure)(lambda progn: (_coconut_where_shown_0(progn), _coconut_where_code_0, prefs.prefColumns))  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserFailure)  #162 (line in Coconut source)


def renderFailure(failure: ParserFailure[ParserHelp], progn: str) -> (_coconut.typing.Tuple[str, ExitCode]):  #204 (line in Coconut source)
    """
    renderFailure :: ParserFailure ParserHelp -> String -> (String, ExitCode)
    -- the text to print (the help, an error with the usage line, or an
    --  info option's text) and the exit code
    """  #209 (line in Coconut source)
    _coconut_where_h_0, _coconut_where_code_1, _coconut_where_width_0 = failure.execFailure(progn)  #211 (line in Coconut source)


# Running parsers:


    return (renderHelp(_coconut_where_width_0, _coconut_where_h_0), _coconut_where_code_1)  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderFailure)  #204 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def execParserPure(prefs: ParserPrefs, parser_info: ParserInfo[_coconut_typevar_A_0], args: _coconut.typing.Iterable[str]) -> ParserResult[_coconut_typevar_A_0]:  #217 (line in Coconut source)
    """
    execParserPure :: ParserPrefs -> ParserInfo a -> [String] -> ParserResult a
    """  #220 (line in Coconut source)
    arg_list = tuple(args)  #221 (line in Coconut source)
    completing = isCompletionRequest(arg_list)  #222 (line in Coconut source)
    parser = ParserInfo(bashCompletionParser(parser_info, prefs)) if completing else parser_info  #223 (line in Coconut source)
    _coconut_case_match_to_0 = runParserInfo(prefs, T.cast(T.Any, parser), arg_list)  #224 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #225 (line in Coconut source)
    if TYPE_CHECKING:  #225 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #225 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #225 (line in Coconut source)
        x = _coconut_sentinel  #225 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #225 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #225 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #225 (line in Coconut source)
            _coconut_case_match_check_0 = True  #225 (line in Coconut source)
    if _coconut_case_match_check_0:  #225 (line in Coconut source)
        x = _coconut_match_set_name_x  #225 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #225 (line in Coconut source)
        if completing:  #226 (line in Coconut source)
            return _coconut_tail_call_of(CompletionInvoked)(x)  #226 (line in Coconut source)
        return _coconut_tail_call_of(Success)(x)  #226 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #227 (line in Coconut source)
        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #227 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #227 (line in Coconut source)
            _coconut_match_set_name_contexts = _coconut_sentinel  #227 (line in Coconut source)
            err = _coconut_sentinel  #227 (line in Coconut source)
            contexts = _coconut_sentinel  #227 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #227 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #227 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_temp_29[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Failed):  #227 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Failed, 'Failed', 2)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_31[0]  #227 (line in Coconut source)
                        _coconut_match_set_name_contexts = _coconut_match_temp_31[1]  #227 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #227 (line in Coconut source)
        if _coconut_case_match_check_0:  #227 (line in Coconut source)
            err = _coconut_match_set_name_err  #227 (line in Coconut source)
            contexts = _coconut_match_set_name_contexts  #227 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #227 (line in Coconut source)
            return _coconut_tail_call_of(Failure)(parserFailure(prefs, parser_info, err, contexts))  #228 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #229 (line in Coconut source)
        if TYPE_CHECKING:  #229 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #229 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #229 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #229 (line in Coconut source)
                _coconut_case_match_check_0 = True  #229 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #229 (line in Coconut source)
            return _coconut_tail_call_of(Failure)(parserFailure(prefs, parser_info, UnknownError(), ()))  #230 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #224 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #224 (line in Coconut source)
                _coconut.match_already_handled()  #224 (line in Coconut source)
            else:  #224 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #224 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(execParserPure)  #217 (line in Coconut source)


if TYPE_CHECKING:  #233 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def getParseResult(result: ParserResult[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #233 (line in Coconut source)
        """
    getParseResult :: ParserResult a -> Maybe a
    """  #233 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, Success, 'Success', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        if _coconut.isinstance(result, Success):  #238 (line in Coconut source)
            x = _coconut.fields_of(Success)(result)[0]  #238 (line in Coconut source)
            return Just(x)  #238 (line in Coconut source)
        return nothing  #239 (line in Coconut source)


else:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    @_coconut_match_params('1 result')  #236 (line in Coconut source)
    def getParseResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)
        """
    getParseResult :: ParserResult a -> Maybe a
    """  #233 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        if not _coconut_match_check_3:  #238 (line in Coconut source)
            if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Success):  #238 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Success, 'Success', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_3 = True  #238 (line in Coconut source)
            if _coconut_match_check_3:  #238 (line in Coconut source)
                x = _coconut_match_set_name_x  #238 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #238 (line in Coconut source)

        if not _coconut_match_check_3:  #239 (line in Coconut source)
            if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_3 = True  #239 (line in Coconut source)
            if _coconut_match_check_3:  #239 (line in Coconut source)

                return nothing  #239 (line in Coconut source)



        if _coconut_match_check_3 is False:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getParseResult[A]:', _coconut_match_args, _coconut_match_kwargs)  #233 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def handleParseResult(result: ParserResult[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #242 (line in Coconut source)
    """
    handleParseResult :: ParserResult a -> IO a
    -- the value, or prints the help or error (to stdout for --help, stderr
    --  for errors) and exits
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _handle(result))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleParseResult)  #242 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def _handle(result: ParserResult) -> T.Any:  #251 (line in Coconut source)

        _coconut_case_fields_15 = _coconut_match_fields(None, Success, 'Success', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, CompletionInvoked, 'CompletionInvoked', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        if _coconut.isinstance(result, Success):  #253 (line in Coconut source)
            x = _coconut.fields_of(Success)(result)[0]  #253 (line in Coconut source)
            return x  #253 (line in Coconut source)
        if _coconut.isinstance(result, Failure):  #254 (line in Coconut source)
            failure = _coconut.fields_of(Failure)(result)[0]  #254 (line in Coconut source)
            text, code = renderFailure(failure, unIO(getProgName))  #255 (line in Coconut source)
            print(text, file=_sys.stdout if (isinstance)(code, ExitSuccess) else _sys.stderr)  #256 (line in Coconut source)
            return unIO(exitWith(code))  #257 (line in Coconut source)
        if _coconut.isinstance(result, CompletionInvoked):  #258 (line in Coconut source)
            completion = _coconut.fields_of(CompletionInvoked)(result)[0]  #258 (line in Coconut source)
            print(unIO(completion.execCompletion(unIO(getProgName))), end="")  #259 (line in Coconut source)
            return unIO(exitWith(ExitSuccess()))  #260 (line in Coconut source)


        raise _coconut.NotImplementedError  #251 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(result: ParserResult) -> None:  #251 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(result, _coconut.unhandled_data_type(Failure, 1)[0] or Failure) or _coconut.isinstance(result, _coconut.unhandled_data_type(CompletionInvoked, 1)[0] or CompletionInvoked):  #251 (line in Coconut source)
            pass  #251 (line in Coconut source)
        else:  #251 (line in Coconut source)
            _coconut.match_must_be_total(result)  #251 (line in Coconut source)

else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'ParserResult', "return": 'T.Any'})  #252 (line in Coconut source)
    def _handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        if not _coconut_match_check_4:  #253 (line in Coconut source)
            if _coconut_match_args_len == 1:  #253 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Success):  #253 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Success, 'Success', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #253 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36[0]  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_4 = True  #253 (line in Coconut source)
            if _coconut_match_check_4:  #253 (line in Coconut source)
                x = _coconut_match_set_name_x  #253 (line in Coconut source)

                return x  #253 (line in Coconut source)

        if not _coconut_match_check_4:  #254 (line in Coconut source)
            if _coconut_match_args_len == 1:  #254 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Failure):  #254 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #254 (line in Coconut source)
                        _coconut_match_set_name_failure = _coconut_match_temp_38[0]  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_4 = True  #254 (line in Coconut source)
            if _coconut_match_check_4:  #254 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #254 (line in Coconut source)

                text, code = renderFailure(failure, unIO(getProgName))  #255 (line in Coconut source)
                print(text, file=_sys.stdout if (isinstance)(code, ExitSuccess) else _sys.stderr)  #256 (line in Coconut source)
                return _coconut_tail_call_of(unIO)(exitWith(code))  #257 (line in Coconut source)

        if not _coconut_match_check_4:  #258 (line in Coconut source)
            if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, CompletionInvoked):  #258 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, CompletionInvoked, 'CompletionInvoked', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_completion = _coconut_match_temp_40[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_4 = True  #258 (line in Coconut source)
            if _coconut_match_check_4:  #258 (line in Coconut source)
                completion = _coconut_match_set_name_completion  #258 (line in Coconut source)

                print(unIO(completion.execCompletion(unIO(getProgName))), end="")  #259 (line in Coconut source)
                return _coconut_tail_call_of(unIO)(exitWith(ExitSuccess()))  #260 (line in Coconut source)



        if _coconut_match_check_4 is False:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle:', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #263 (line in Coconut source)
def customExecParser(prefs: ParserPrefs, parser_info: ParserInfo[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #263 (line in Coconut source)
    """
    customExecParser :: ParserPrefs -> ParserInfo a -> IO a
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (_handle)((execParserPure)(prefs, parser_info, unIO(getArgs))))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customExecParser)  #263 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def execParser(parser_info: ParserInfo[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #270 (line in Coconut source)
    """
    execParser :: ParserInfo a -> IO a
    -- parses the program's arguments, or prints the help or an error and exits
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(customExecParser)(defaultPrefs, parser_info)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execParser)  #270 (line in Coconut source)


__all__ = [  #278 (line in Coconut source)
    "helper",  #279 (line in Coconut source)
    "helperWith",  #280 (line in Coconut source)
    "hsubparser",  #281 (line in Coconut source)
    "simpleVersioner",  #282 (line in Coconut source)
    "parserFailure",  #283 (line in Coconut source)
    "renderFailure",  #284 (line in Coconut source)
    "execParserPure",  #285 (line in Coconut source)
    "getParseResult",  #286 (line in Coconut source)
    "handleParseResult",  #287 (line in Coconut source)
    "customExecParser",  #288 (line in Coconut source)
    "execParser"]  #289 (line in Coconut source)

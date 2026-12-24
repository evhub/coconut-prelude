#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1f15e11c

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from prelude.Options.Applicative.Builder import Mod  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import long  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import short  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import help  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import hidden  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import noGlobal  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import value  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import metavar  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import noArgError  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import option  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import infoOption  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import subparser  #15 (line in Coconut source)
from prelude.Options.Applicative.Builder import defaultPrefs  #15 (line in Coconut source)
from prelude.Options.Applicative.Common import mapParser  #30 (line in Coconut source)
from prelude.Options.Applicative.Common import runParserInfo  #30 (line in Coconut source)
from prelude.Options.Applicative.Common import commandContext  #30 (line in Coconut source)
from prelude.Options.Applicative.Common import Failed  #30 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import Chunk  #36 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import noChunk  #36 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import stringChunk  #36 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import vcatChunks  #36 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import _coconut_op_U3c_U3c_U2b_U3e_U3e  #36 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import descriptionHelp  #43 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import errorHelp  #43 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import footerHelp  #43 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import headerHelp  #43 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import missingDesc  #43 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import parserGlobals  #43 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import parserHelp  #43 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import parserUsage  #43 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import suggestionsHelp  #43 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import usageHelp  #43 (line in Coconut source)
from prelude.Options.Applicative.Help.Levenshtein import editDistance  #55 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import Doc  #56 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import above  #56 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import indent  #56 (line in Coconut source)
from prelude.Options.Applicative.Help.Pretty import pretty  #56 (line in Coconut source)
from prelude.Options.Applicative.Types import ParseError  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import ErrorMsg  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import InfoMsg  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import ShowHelpText  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import UnknownError  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import MissingError  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import ExpectsArgError  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import UnexpectedError  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import CmdStart  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import readerAsk  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import readerAbort  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import Option  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import optionNames  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import CmdReader  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import Parser  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import Mult  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserInfo  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserPrefs  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import Context  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserHelp  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import renderHelp  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserFailure  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import ParserResult  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import Success  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import Failure  #57 (line in Coconut source)
from prelude.Options.Applicative.Types import CompletionInvoked  #57 (line in Coconut source)
from prelude.System.Environment import getArgs  #85 (line in Coconut source)
from prelude.System.Environment import getProgName  #85 (line in Coconut source)
from prelude.System.Exit import ExitCode  #86 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #86 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #86 (line in Coconut source)
from prelude.System.Exit import exitWith  #86 (line in Coconut source)


# Common options:


@_coconut_tco  #92 (line in Coconut source)
def helperWith(mod: Mod) -> Parser[_coconut.typing.Callable[[T.Any], T.Any]]:  #92 (line in Coconut source)
    """
    helperWith :: Mod OptionFields (a -> a) -> Parser (a -> a)
    -- helper, with your own names and help
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(option)(  #97 (line in Coconut source)
        readerAsk.__bind__(lambda name: readerAbort(ShowHelpText(Just(name)))),  #98 (line in Coconut source)
        mconcat([  #99 (line in Coconut source)
                value(ident),  #101 (line in Coconut source)
                metavar(""),  #102 (line in Coconut source)
                noGlobal,  #103 (line in Coconut source)
                noArgError(ShowHelpText(nothing)),  #104 (line in Coconut source)
                hidden,  #105 (line in Coconut source)
                mod]))  #106 (line in Coconut source)


#: helper :: Parser (a -> a)
#: -- --help and -h, which print the help text (or with --help COMMAND, that
#: --  command's) and exit (use p <**> helper)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(helperWith)  #92 (line in Coconut source)


helper: Parser[_coconut.typing.Callable[[T.Any], T.Any]] = helperWith(  #115 (line in Coconut source)
    mconcat([long("help"), short("h"), help("Show this help text")]))  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def hsubparser(mod: Mod) -> Parser[T.Any]:  #120 (line in Coconut source)
    """
    hsubparser :: Mod CommandFields a -> Parser a
    -- subparser, with --help added to each command
    """  #124 (line in Coconut source)
    _coconut_where_helped_0 = tuple(  #126 (line in Coconut source)
        ((name, sub._replace(infoParser=(apFlipped)(sub.infoParser, helper)))  #127 (line in Coconut source)
        for name, sub in mod.commands))  #128 (line in Coconut source)


    return _coconut_tail_call_of(subparser)(mod._replace(commands=_coconut_where_helped_0))  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsubparser)  #120 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def simpleVersioner(version: str) -> Parser[_coconut.typing.Callable[[T.Any], T.Any]]:  #132 (line in Coconut source)
    """
    simpleVersioner :: String -> Parser (a -> a)
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(infoOption)(  #136 (line in Coconut source)
        version, mconcat([long("version"), help("Show version information"), hidden]))  #137 (line in Coconut source)


# Failures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleVersioner)  #132 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _did_you_mean(arg: str, p: Parser) -> Chunk[Doc]:  #144 (line in Coconut source)
    """The options and commands of p that are almost arg."""  #145 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def _coconut_where_names_0(unreachable: bool, o: Option) -> _coconut.typing.Iterable[str]:  #146 (line in Coconut source)
        if not (isinstance)(o.optMain, CmdReader):  #148 (line in Coconut source)
            return _coconut_tail_call_of(optionNames)(o)  #148 (line in Coconut source)
        return [] if unreachable else map(_coconut.operator.itemgetter((0)), o.optMain.commands)  #149 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_names_0, None, lambda: {"bool": lambda: bool, "Option": lambda: Option, "_coconut": lambda: _coconut, "str": lambda: str})  #147 (line in Coconut source)


    _coconut_where_typed_0 = arg.partition("=")[0] if arg.startswith("--") else arg  #153 (line in Coconut source)
    _coconut_where_close_0 = [  #154 (line in Coconut source)
        name  #155 (line in Coconut source)
        for name in dict.fromkeys(flatten(mapParser(_coconut_where_names_0, p)))  #156 (line in Coconut source)
        if editDistance(name, _coconut_where_typed_0) < 3]  #157 (line in Coconut source)
    _coconut_where_prose_0 = "Did you mean this?" if len(_coconut_where_close_0) < 2 else "Did you mean one of these?"  #159 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda doc: (above)(pretty(_coconut_where_prose_0), indent(4, doc)), vcatChunks(map(stringChunk, _coconut_where_close_0)))  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_did_you_mean)  #144 (line in Coconut source)


if TYPE_CHECKING:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def _suggestions(err: ParseError) -> Chunk[Doc]:  #162 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, UnexpectedError, 'UnexpectedError', 2)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        if _coconut.isinstance(err, UnexpectedError):  #164 (line in Coconut source)
            arg = _coconut.fields_of(UnexpectedError)(err)[0]  #164 (line in Coconut source)
            p = _coconut.fields_of(UnexpectedError)(err)[1]  #164 (line in Coconut source)
            return _did_you_mean(arg, p)  #164 (line in Coconut source)
        return noChunk  #165 (line in Coconut source)


else:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    @_coconut_match_params('1 err', {"err": 'ParseError', "return": 'Chunk[Doc]'})  #163 (line in Coconut source)
    def _suggestions(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, UnexpectedError):  #164 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, UnexpectedError, 'UnexpectedError', 2)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_1[0]  #164 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_1[1]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #164 (line in Coconut source)
                p = _coconut_match_set_name_p  #164 (line in Coconut source)

                return _coconut_tail_call_of(_did_you_mean)(arg, p)  #164 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)

                return noChunk  #165 (line in Coconut source)



        if _coconut_match_check_0 is False:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _suggestions:', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)




if TYPE_CHECKING:  #168 (line in Coconut source)
    def _shows_help(prefs: ParserPrefs, err: ParseError) -> bool:  #168 (line in Coconut source)
        """Whether an error comes with the whole help text."""  #168 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, ShowHelpText, 'ShowHelpText', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, InfoMsg, 'InfoMsg', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, CmdStart, 'CmdStart', 0)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        if _coconut.isinstance(err, ShowHelpText):  #171 (line in Coconut source)
            return True  #171 (line in Coconut source)
        if _coconut.isinstance(err, InfoMsg):  #172 (line in Coconut source)
            return False  #172 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(CmdStart, _coconut.typing.cast(CmdStart, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #173 (line in Coconut source)
        if _coconut.isinstance(err, MissingError) and _coconut.bool():  #173 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(MissingError)(err)[0]  #173 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #173 (line in Coconut source)
            if prefs.prefShowHelpOnEmpty:  #173 (line in Coconut source)
                return True  #173 (line in Coconut source)
        return prefs.prefShowHelpOnError  #174 (line in Coconut source)


else:  #168 (line in Coconut source)
    @_coconut_match_params('2 prefs, err', {"prefs": 'ParserPrefs', "err": 'ParseError', "return": 'bool'})  #168 (line in Coconut source)
    def _shows_help(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)
        """Whether an error comes with the whole help text."""  #168 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
        if not _coconut_match_check_1:  #171 (line in Coconut source)
            if _coconut_match_args_len == 2:  #171 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ShowHelpText):  #171 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ShowHelpText, 'ShowHelpText', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)

                return True  #171 (line in Coconut source)

        if not _coconut_match_check_1:  #172 (line in Coconut source)
            if _coconut_match_args_len == 2:  #172 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, InfoMsg):  #172 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, InfoMsg, 'InfoMsg', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_1 = True  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)

                return False  #172 (line in Coconut source)

        if not _coconut_match_check_1:  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, MissingError):  #173 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #173 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #173 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, CmdStart):  #173 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, CmdStart, 'CmdStart', 0)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #173 (line in Coconut source)
                                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                                    _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #173 (line in Coconut source)
                if prefs.prefShowHelpOnEmpty:  #173 (line in Coconut source)

                    return True  #173 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    _coconut_match_check_1 = False  #173 (line in Coconut source)

        if not _coconut_match_check_1:  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #174 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_1 = True  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #174 (line in Coconut source)

                return prefs.prefShowHelpOnError  #174 (line in Coconut source)



        if _coconut_match_check_1 is False:  #168 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shows_help:', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)




if TYPE_CHECKING:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def _message(prefs: ParserPrefs, err: ParseError) -> Chunk[Doc]:  #177 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #177 (line in Coconut source)
            if _coconut.isinstance(err, _coconut.unhandled_data_type(ErrorMsg, 1)[0] or ErrorMsg) or _coconut.isinstance(err, _coconut.unhandled_data_type(InfoMsg, 1)[0] or InfoMsg) or _coconut.isinstance(err, _coconut.unhandled_data_type(MissingError, 2)[0] or MissingError) or _coconut.isinstance(err, _coconut.unhandled_data_type(ExpectsArgError, 1)[0] or ExpectsArgError) or _coconut.isinstance(err, _coconut.unhandled_data_type(UnexpectedError, 2)[0] or UnexpectedError) or _coconut.isinstance(err, _coconut.unhandled_data_type(ShowHelpText, 1)[0] or ShowHelpText) or _coconut.isinstance(err, _coconut.unhandled_data_type(UnknownError, 0)[0] or UnknownError):  #177 (line in Coconut source)
                pass  #177 (line in Coconut source)
            else:  #177 (line in Coconut source)
                _coconut.match_must_be_total(err)  #177 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ErrorMsg, 'ErrorMsg', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, InfoMsg, 'InfoMsg', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, CmdStart, 'CmdStart', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ExpectsArgError, 'ExpectsArgError', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, UnexpectedError, 'UnexpectedError', 2)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, ShowHelpText, 'ShowHelpText', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, UnknownError, 'UnknownError', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        if (_coconut.isinstance(err, ErrorMsg) or _coconut.isinstance(err, InfoMsg)):  #179 (line in Coconut source)
            msg = _coconut_sentinel  #179 (line in Coconut source)
            return stringChunk(msg)  #179 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(CmdStart, _coconut.typing.cast(CmdStart, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #180 (line in Coconut source)
        if _coconut.isinstance(err, MissingError) and _coconut.bool():  #180 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(MissingError)(err)[0]  #180 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #180 (line in Coconut source)
            if prefs.prefShowHelpOnEmpty:  #180 (line in Coconut source)
                return noChunk  #180 (line in Coconut source)
        if _coconut.isinstance(err, MissingError):  #181 (line in Coconut source)
            p = _coconut.fields_of(MissingError)(err)[1]  #181 (line in Coconut source)
            return (_coconut_op_U3c_U3c_U2b_U3e_U3e)(stringChunk("Missing:"), missingDesc(prefs, p))  #181 (line in Coconut source)
        if _coconut.isinstance(err, ExpectsArgError):  #182 (line in Coconut source)
            name = _coconut_sentinel  #182 (line in Coconut source)
            return stringChunk(  #182 (line in Coconut source)
                f"The option `{name}` expects an argument.")  #183 (line in Coconut source)
        if _coconut.isinstance(err, UnexpectedError):  #185 (line in Coconut source)
            arg = _coconut_sentinel  #185 (line in Coconut source)
            return stringChunk(f"Invalid {'option' if arg.startswith('-') else 'argument'} `{arg}'")  #186 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(UnknownError, _coconut.typing.cast(UnknownError, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #187 (line in Coconut source)
        if (_coconut.isinstance(err, ShowHelpText) or _coconut.is_instance(err, _coconut_case_instance_2)):  #187 (line in Coconut source)
            return noChunk  #187 (line in Coconut source)


        raise _coconut.NotImplementedError  #177 (line in Coconut source)
else:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    @_coconut_match_params('2 prefs, err', {"prefs": 'ParserPrefs', "err": 'ParseError', "return": 'Chunk[Doc]'})  #178 (line in Coconut source)
    def _message(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        if not _coconut_match_check_2:  #179 (line in Coconut source)
            if _coconut_match_args_len == 2:  #179 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_2 = True  #179 (line in Coconut source)
            if _coconut_match_check_2:  #179 (line in Coconut source)
                _coconut_match_check_2 = False  #179 (line in Coconut source)
                if not _coconut_match_check_2:  #179 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, ErrorMsg):  #179 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ErrorMsg, 'ErrorMsg', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #179 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_11[0]  #179 (line in Coconut source)
                            _coconut_match_check_2 = True  #179 (line in Coconut source)
                    if _coconut_match_check_2:  #179 (line in Coconut source)
                        msg = _coconut_match_set_name_msg  #179 (line in Coconut source)

                if not _coconut_match_check_2:  #179 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_10  #179 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, InfoMsg):  #179 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, InfoMsg, 'InfoMsg', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #179 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_13[0]  #179 (line in Coconut source)
                            _coconut_match_check_2 = True  #179 (line in Coconut source)
                    if _coconut_match_check_2:  #179 (line in Coconut source)
                        msg = _coconut_match_set_name_msg  #179 (line in Coconut source)


            if _coconut_match_check_2:  #179 (line in Coconut source)

                return _coconut_tail_call_of(stringChunk)(msg)  #179 (line in Coconut source)

        if not _coconut_match_check_2:  #180 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #180 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #180 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, MissingError):  #180 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #180 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[0]  #180 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, CmdStart):  #180 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, CmdStart, 'CmdStart', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #180 (line in Coconut source)
                                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                    _coconut_match_check_2 = True  #180 (line in Coconut source)
            if _coconut_match_check_2:  #180 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #180 (line in Coconut source)
                if prefs.prefShowHelpOnEmpty:  #180 (line in Coconut source)

                    return noChunk  #180 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_2 = False  #180 (line in Coconut source)

        if not _coconut_match_check_2:  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("prefs" not in _coconut_match_kwargs):  #181 (line in Coconut source)
                _coconut_match_set_name_prefs = _coconut_match_args[0]  #181 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, MissingError):  #181 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, MissingError, 'MissingError', 2)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #181 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_19[1]  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)
                prefs = _coconut_match_set_name_prefs  #181 (line in Coconut source)
                p = _coconut_match_set_name_p  #181 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3c_U2b_U3e_U3e))(stringChunk("Missing:"), missingDesc(prefs, p))  #181 (line in Coconut source)

        if not _coconut_match_check_2:  #182 (line in Coconut source)
            if _coconut_match_args_len == 2:  #182 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, ExpectsArgError):  #182 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, ExpectsArgError, 'ExpectsArgError', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #182 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_21[0]  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_2 = True  #182 (line in Coconut source)
            if _coconut_match_check_2:  #182 (line in Coconut source)
                name = _coconut_match_set_name_name  #182 (line in Coconut source)

                return _coconut_tail_call_of(stringChunk)(  #182 (line in Coconut source)
                    f"The option `{name}` expects an argument.")  #183 (line in Coconut source)

        if not _coconut_match_check_2:  #185 (line in Coconut source)
            if _coconut_match_args_len == 2:  #185 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, UnexpectedError):  #185 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, UnexpectedError, 'UnexpectedError', 2)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_23[0]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_2 = True  #185 (line in Coconut source)
            if _coconut_match_check_2:  #185 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #185 (line in Coconut source)

                return _coconut_tail_call_of(stringChunk)(f"Invalid {'option' if arg.startswith('-') else 'argument'} `{arg}'")  #186 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2:  #187 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                _coconut_match_check_2 = False  #187 (line in Coconut source)
                if not _coconut_match_check_2:  #187 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, ShowHelpText):  #187 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, ShowHelpText, 'ShowHelpText', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #187 (line in Coconut source)
                            _coconut_match_check_2 = True  #187 (line in Coconut source)

                if not _coconut_match_check_2:  #187 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24  #187 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, UnknownError):  #187 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, UnknownError, 'UnknownError', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #187 (line in Coconut source)
                            _coconut_match_check_2 = True  #187 (line in Coconut source)


            if _coconut_match_check_2:  #187 (line in Coconut source)

                return noChunk  #187 (line in Coconut source)



        if _coconut_match_check_2 is False:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _message:', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)




@_coconut_tco  #190 (line in Coconut source)
def parserFailure(  #190 (line in Coconut source)
    prefs: ParserPrefs,  #191 (line in Coconut source)
    parser_info: ParserInfo,  #192 (line in Coconut source)
    err: ParseError,  #193 (line in Coconut source)
    contexts: _coconut.typing.Sequence[Context]  #194 (line in Coconut source)
    ) -> ParserFailure[ParserHelp]:  #195 (line in Coconut source)
    """
    parserFailure :: ParserPrefs -> ParserInfo a -> ParseError -> [Context] -> ParserFailure ParserHelp
    -- what to show for an error in a command (contexts has the commands that
    --  it's in, innermost first). For example, this shows the help text:
    --  handleParseResult(Failure(parserFailure(prefs, info, ShowHelpText(nothing), [])))
    """  #201 (line in Coconut source)
    _coconut_where_outer_0 = contexts[0].info if contexts else parser_info  #203 (line in Coconut source)
    _coconut_where_asked_0 = (  #204 (line in Coconut source)
        commandContext(_coconut_where_outer_0, err.command.x)  #205 (line in Coconut source)
        if (isinstance)(err, ShowHelpText) and (isinstance)(err.command, Just) else ())  #206 (line in Coconut source)
    _coconut_where_inside_0 = _coconut_where_asked_0 + tuple(contexts)  #208 (line in Coconut source)
    _coconut_where_current_0 = _coconut_where_inside_0[0].info if _coconut_where_inside_0 else parser_info  #209 (line in Coconut source)
    _coconut_where_code_0 = (  #210 (line in Coconut source)
        ExitSuccess()  #211 (line in Coconut source)
        if (isinstance)(err, (ShowHelpText, InfoMsg))  #212 (line in Coconut source)
        else ExitFailure(parser_info.infoFailureCode))  #213 (line in Coconut source)
    _coconut_where_parents_0 = (  #215 (line in Coconut source)
        [ctx.info.infoParser for ctx in _coconut_where_inside_0[1:]] + [parser_info.infoParser,] if  #216 (line in Coconut source)
        _coconut_where_inside_0 else [])  #218 (line in Coconut source)

    @_coconut_tco  #221 (line in Coconut source)
    def _coconut_where_shown_0(progn: str) -> ParserHelp:  #221 (line in Coconut source)
        return _coconut_tail_call_of(mconcat)([  #221 (line in Coconut source)
            ParserHelp(),  #222 (line in Coconut source)
            _coconut_where_around_0 if _shows_help(prefs, err) and _coconut_where_current_0.infoFullDesc else ParserHelp(),  #223 (line in Coconut source)
            ParserHelp() if (isinstance)(err, InfoMsg) else _coconut_where_usage_0(progn),  #224 (line in Coconut source)
            suggestionsHelp(_suggestions(err)),  #225 (line in Coconut source)
            parserGlobals(  #226 (line in Coconut source)
                prefs, reduce(Mult, _coconut_where_parents_0)  #227 (line in Coconut source)
            ) if prefs.prefHelpShowGlobal and _coconut_where_parents_0 else ParserHelp(),  #228 (line in Coconut source)
            errorHelp(_message(prefs, err))])  #229 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_shown_0, None, lambda: {"str": lambda: str, "ParserHelp": lambda: ParserHelp})  #221 (line in Coconut source)


    _coconut_where_around_0 = mconcat([  #232 (line in Coconut source)
        headerHelp(_coconut_where_current_0.infoHeader),  #233 (line in Coconut source)
        footerHelp(_coconut_where_current_0.infoFooter),  #234 (line in Coconut source)
        parserHelp(prefs, _coconut_where_current_0.infoParser)])  #235 (line in Coconut source)

    @_coconut_tco  #238 (line in Coconut source)
    def _coconut_where_usage_0(progn: str) -> ParserHelp:  #238 (line in Coconut source)
        _coconut_where_names_1 = [ctx.name for ctx in _coconut_where_inside_0][::-1]  #242 (line in Coconut source)


        return _coconut_tail_call_of(usageHelp(  #239 (line in Coconut source)
            Chunk(Just(parserUsage(prefs, _coconut_where_current_0.infoParser, " ".join([progn, *_coconut_where_names_1]))))  #240 (line in Coconut source)
            ).__mappend__)(descriptionHelp(_coconut_where_current_0.infoProgDesc if _coconut_where_current_0.infoFullDesc else noChunk))  #241 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_usage_0, None, lambda: {"str": lambda: str, "ParserHelp": lambda: ParserHelp})  #238 (line in Coconut source)


    return _coconut_tail_call_of(ParserFailure)(lambda progn: (_coconut_where_shown_0(progn), _coconut_where_code_0, prefs.prefColumns))  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parserFailure)  #190 (line in Coconut source)


def renderFailure(failure: ParserFailure[ParserHelp], progn: str) -> (_coconut.typing.Tuple[str, ExitCode]):  #245 (line in Coconut source)
    """
    renderFailure :: ParserFailure ParserHelp -> String -> (String, ExitCode)
    -- the text to print (the help, an error with the usage line, or an
    --  info option's text) and the exit code
    """  #250 (line in Coconut source)
    _coconut_where_h_0, _coconut_where_code_1, _coconut_where_width_0 = failure.execFailure(progn)  #252 (line in Coconut source)


# Running parsers:


    return (renderHelp(_coconut_where_width_0, _coconut_where_h_0), _coconut_where_code_1)  #251 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderFailure)  #245 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def execParserPure(  #258 (line in Coconut source)
    prefs: ParserPrefs,  #259 (line in Coconut source)
    parser_info: ParserInfo[_coconut_typevar_A_0],  #260 (line in Coconut source)
    args: _coconut.typing.Iterable[str]  #261 (line in Coconut source)
    ) -> ParserResult[_coconut_typevar_A_0]:  #262 (line in Coconut source)
    """
    execParserPure :: ParserPrefs -> ParserInfo a -> [String] -> ParserResult a
    """  #265 (line in Coconut source)
    arg_list = tuple(args)  #266 (line in Coconut source)
    completing = isCompletionRequest(arg_list)  #267 (line in Coconut source)
    parser = (  #268 (line in Coconut source)
        ParserInfo(bashCompletionParser(parser_info, prefs))  #269 (line in Coconut source)
        if completing  #270 (line in Coconut source)
        else parser_info)  #271 (line in Coconut source)
    _coconut_case_match_to_0 = runParserInfo(prefs, T.cast(T.Any, parser), arg_list)  #273 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #274 (line in Coconut source)
    if TYPE_CHECKING:  #274 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #274 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #274 (line in Coconut source)
        x = _coconut_sentinel  #274 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #274 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #274 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #274 (line in Coconut source)
            _coconut_case_match_check_0 = True  #274 (line in Coconut source)
    if _coconut_case_match_check_0:  #274 (line in Coconut source)
        x = _coconut_match_set_name_x  #274 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #274 (line in Coconut source)
        if completing:  #275 (line in Coconut source)
            return _coconut_tail_call_of(CompletionInvoked)(x)  #275 (line in Coconut source)
        return _coconut_tail_call_of(Success)(x)  #275 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #276 (line in Coconut source)
        if TYPE_CHECKING:  #276 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #276 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #276 (line in Coconut source)
            _coconut_match_set_name_contexts = _coconut_sentinel  #276 (line in Coconut source)
            err = _coconut_sentinel  #276 (line in Coconut source)
            contexts = _coconut_sentinel  #276 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #276 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #276 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_temp_29[0]  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Failed):  #276 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Failed, 'Failed', 2)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_31[0]  #276 (line in Coconut source)
                        _coconut_match_set_name_contexts = _coconut_match_temp_31[1]  #276 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #276 (line in Coconut source)
        if _coconut_case_match_check_0:  #276 (line in Coconut source)
            err = _coconut_match_set_name_err  #276 (line in Coconut source)
            contexts = _coconut_match_set_name_contexts  #276 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #276 (line in Coconut source)
            return _coconut_tail_call_of(Failure)(parserFailure(prefs, parser_info, err, contexts))  #277 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #278 (line in Coconut source)
        if TYPE_CHECKING:  #278 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #278 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #278 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #278 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #278 (line in Coconut source)
                _coconut_case_match_check_0 = True  #278 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #278 (line in Coconut source)
            return _coconut_tail_call_of(Failure)(parserFailure(prefs, parser_info, UnknownError(), ()))  #279 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #273 (line in Coconut source)
        if TYPE_CHECKING:  #273 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #273 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #273 (line in Coconut source)
                _coconut.match_already_handled()  #273 (line in Coconut source)
            else:  #273 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #273 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(execParserPure)  #258 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def getParseResult(result: ParserResult[_coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #282 (line in Coconut source)
        """
    getParseResult :: ParserResult a -> Maybe a
    """  #282 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, Success, 'Success', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
        if _coconut.isinstance(result, Success):  #287 (line in Coconut source)
            x = _coconut.fields_of(Success)(result)[0]  #287 (line in Coconut source)
            return Just(x)  #287 (line in Coconut source)
        return nothing  #288 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    @_coconut_match_params('1 result')  #285 (line in Coconut source)
    def getParseResult(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """
    getParseResult :: ParserResult a -> Maybe a
    """  #282 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        if not _coconut_match_check_3:  #287 (line in Coconut source)
            if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Success):  #287 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Success, 'Success', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #287 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_3 = True  #287 (line in Coconut source)
            if _coconut_match_check_3:  #287 (line in Coconut source)
                x = _coconut_match_set_name_x  #287 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #287 (line in Coconut source)

        if not _coconut_match_check_3:  #288 (line in Coconut source)
            if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_3 = True  #288 (line in Coconut source)
            if _coconut_match_check_3:  #288 (line in Coconut source)

                return nothing  #288 (line in Coconut source)



        if _coconut_match_check_3 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getParseResult[A]:', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def handleParseResult(result: ParserResult[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #291 (line in Coconut source)
    """
    handleParseResult :: ParserResult a -> IO a
    -- the value, or prints the help or error (to stdout for --help, stderr
    --  for errors) and exits
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _handle(result))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleParseResult)  #291 (line in Coconut source)


if TYPE_CHECKING:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    def _handle(result: ParserResult) -> T.Any:  #300 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #300 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(result, _coconut.unhandled_data_type(Failure, 1)[0] or Failure) or _coconut.isinstance(result, _coconut.unhandled_data_type(CompletionInvoked, 1)[0] or CompletionInvoked):  #300 (line in Coconut source)
                pass  #300 (line in Coconut source)
            else:  #300 (line in Coconut source)
                _coconut.match_must_be_total(result)  #300 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Success, 'Success', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, CompletionInvoked, 'CompletionInvoked', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        if _coconut.isinstance(result, Success):  #302 (line in Coconut source)
            x = _coconut.fields_of(Success)(result)[0]  #302 (line in Coconut source)
            return x  #302 (line in Coconut source)
        if _coconut.isinstance(result, Failure):  #303 (line in Coconut source)
            failure = _coconut.fields_of(Failure)(result)[0]  #303 (line in Coconut source)
            text, code = renderFailure(failure, unIO(getProgName))  #304 (line in Coconut source)
            print(text, file=_sys.stdout if (isinstance)(code, ExitSuccess) else _sys.stderr)  #305 (line in Coconut source)
            return unIO(exitWith(code))  #306 (line in Coconut source)
        if _coconut.isinstance(result, CompletionInvoked):  #307 (line in Coconut source)
            completion = _coconut.fields_of(CompletionInvoked)(result)[0]  #307 (line in Coconut source)
            print(unIO(completion.execCompletion(unIO(getProgName))), end="")  #308 (line in Coconut source)
            return unIO(exitWith(ExitSuccess()))  #309 (line in Coconut source)


        raise _coconut.NotImplementedError  #300 (line in Coconut source)
else:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'ParserResult', "return": 'T.Any'})  #301 (line in Coconut source)
    def _handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #300 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #300 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
        if not _coconut_match_check_4:  #302 (line in Coconut source)
            if _coconut_match_args_len == 1:  #302 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Success):  #302 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Success, 'Success', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #302 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36[0]  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_4 = True  #302 (line in Coconut source)
            if _coconut_match_check_4:  #302 (line in Coconut source)
                x = _coconut_match_set_name_x  #302 (line in Coconut source)

                return x  #302 (line in Coconut source)

        if not _coconut_match_check_4:  #303 (line in Coconut source)
            if _coconut_match_args_len == 1:  #303 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #303 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Failure):  #303 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #303 (line in Coconut source)
                        _coconut_match_set_name_failure = _coconut_match_temp_38[0]  #303 (line in Coconut source)
                        if not _coconut_match_kwargs:  #303 (line in Coconut source)
                            _coconut_match_check_4 = True  #303 (line in Coconut source)
            if _coconut_match_check_4:  #303 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #303 (line in Coconut source)

                text, code = renderFailure(failure, unIO(getProgName))  #304 (line in Coconut source)
                print(text, file=_sys.stdout if (isinstance)(code, ExitSuccess) else _sys.stderr)  #305 (line in Coconut source)
                return _coconut_tail_call_of(unIO)(exitWith(code))  #306 (line in Coconut source)

        if not _coconut_match_check_4:  #307 (line in Coconut source)
            if _coconut_match_args_len == 1:  #307 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, CompletionInvoked):  #307 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, CompletionInvoked, 'CompletionInvoked', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #307 (line in Coconut source)
                        _coconut_match_set_name_completion = _coconut_match_temp_40[0]  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_4 = True  #307 (line in Coconut source)
            if _coconut_match_check_4:  #307 (line in Coconut source)
                completion = _coconut_match_set_name_completion  #307 (line in Coconut source)

                print(unIO(completion.execCompletion(unIO(getProgName))), end="")  #308 (line in Coconut source)
                return _coconut_tail_call_of(unIO)(exitWith(ExitSuccess()))  #309 (line in Coconut source)



        if _coconut_match_check_4 is False:  #300 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handle:', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #312 (line in Coconut source)

@_coconut_tco  #312 (line in Coconut source)
def customExecParser(prefs: ParserPrefs, parser_info: ParserInfo[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #312 (line in Coconut source)
    """
    customExecParser :: ParserPrefs -> ParserInfo a -> IO a
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (_handle)((execParserPure)(prefs, parser_info, unIO(getArgs))))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customExecParser)  #312 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def execParser(parser_info: ParserInfo[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #319 (line in Coconut source)
    """
    execParser :: ParserInfo a -> IO a
    -- parses the program's arguments, or prints the help or an error and exits
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(customExecParser)(defaultPrefs, parser_info)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execParser)  #319 (line in Coconut source)


__all__ = [  #327 (line in Coconut source)
    "helper",  #328 (line in Coconut source)
    "helperWith",  #329 (line in Coconut source)
    "hsubparser",  #330 (line in Coconut source)
    "simpleVersioner",  #331 (line in Coconut source)
    "parserFailure",  #332 (line in Coconut source)
    "renderFailure",  #333 (line in Coconut source)
    "execParserPure",  #334 (line in Coconut source)
    "getParseResult",  #335 (line in Coconut source)
    "handleParseResult",  #336 (line in Coconut source)
    "customExecParser",  #337 (line in Coconut source)
    "execParser"]  #338 (line in Coconut source)

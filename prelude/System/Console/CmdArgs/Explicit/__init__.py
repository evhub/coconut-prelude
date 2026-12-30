#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x522f1169

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../../../prelude-source/System/Console/CmdArgs/Explicit/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Explicit (from the cmdargs package): command lines as
values, which say what each flag and argument does to a value.

    from prelude.System.Console.CmdArgs.Explicit import *

    def put(name: str, s: str, found: (str; str)[]) -> Either[str, (str; str)[]] =
        Right([*found, (name, s)])

    greeter = mode("greeter", [], "Greets people", flagArg(put$("file"), "FILE"), [
        flagOpt("world", ["hello", "h"], put$("hello"), "WHO", "Who to greet"),
        flagReq(["greeting", "g"], put$("greeting"), "MSG", "What to say"),
        flagHelpSimple(found => [*found, ("help", "")]),
    ])

    process(greeter, ["--hello=you", "-g", "hi"])
        == Right([("hello", "you"), ("greeting", "hi")])
    main = processArgs(greeter) >>>= found => print_(found)

A command line is usually easier to get from a record: see
System.Console.CmdArgs.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.base.do_notation import do  #24 (line in Coconut source)
from prelude.base.io import IO  #25 (line in Coconut source)
from prelude.base.io import putStr  #25 (line in Coconut source)
from prelude.base.classes import pure  #26 (line in Coconut source)
from prelude.base.show import show  #27 (line in Coconut source)
from prelude.base.types import Either  #28 (line in Coconut source)
from prelude.base.types import Left  #28 (line in Coconut source)
from prelude.base.types import Right  #28 (line in Coconut source)
from prelude.base.types import either  #28 (line in Coconut source)
from prelude.base.types import error  #28 (line in Coconut source)
from prelude.Data.List import unlines  #29 (line in Coconut source)
from prelude.Data.List import words  #29 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import Complete  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import CompleteDir  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import CompleteFile  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import CompleteValue  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import complete  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.ExpandArgsAt import expandArgsAt  #37 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormat  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormatAll  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormatBash  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormatDefault  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormatOne  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormatZsh  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import helpText  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Process import process  #47 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.SplitJoin import joinArgs  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.SplitJoin import splitArgs  # NOQA (re-exported)  #48 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Arg  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Flag  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagInfo  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagNone  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagOpt  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagOptRare  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagReq  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Group  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Mode  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Update  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import checkMode  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagArg  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagBool  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagNone  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagOpt  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagReq  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import fromFlagOpt  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import fromGroup  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import mode  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeEmpty  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeFlags  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeModes  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modes  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import parseBool  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import remap  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import remap2  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import toGroup  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import HTML  #81 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import TextFormat  #81 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import Wrap  #81 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import defaultWrap  #81 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Loud  #82 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Quiet  #82 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Verbosity  #82 (line in Coconut source)
from prelude.System.Environment import getArgs  #83 (line in Coconut source)
from prelude.System.Environment import getEnvironment  #83 (line in Coconut source)
from prelude.System.Exit import exitFailure  #84 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #84 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #85 (line in Coconut source)
from prelude.System.IO import stderr  #85 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #89 (line in Coconut source)

@do  #88 (line in Coconut source)
async def processArgs(parser: Mode[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #89 (line in Coconut source)
    """
    processArgs :: Mode a -> IO a
    -- the value of the program's own arguments. If they're wrong, it says why,
    --  and exits. Where there's a CMDARGS_COMPLETE, it's the index of an
    --  argument, whose completions are printed instead.
    """  #95 (line in Coconut source)
    environment = dict(await getEnvironment)  #96 (line in Coconut source)
    args = await getArgs  #97 (line in Coconut source)
    if "CMDARGS_COMPLETE" not in environment:  #98 (line in Coconut source)
        return processValueIO(  #99 (line in Coconut source)
            parser, (await expandArgsAt(args)) if parser.modeExpandAt else args)  #100 (line in Coconut source)
    index = _read_int(environment["CMDARGS_COMPLETE"], len(args) - 1)  #102 (line in Coconut source)
    position = _read_int(  #103 (line in Coconut source)
        environment.get("CMDARGS_COMPLETE_POS", ""),  #104 (line in Coconut source)
        len(args[index]) if 0 <= index < len(args) else 0)  #105 (line in Coconut source)
    found = complete(  #107 (line in Coconut source)
        parser, [word for arg in args for word in words(arg)], (index, position))  #108 (line in Coconut source)
    await putStr(unlines([*map(show, found), ""]))  #110 (line in Coconut source)
    return exitSuccess  #111 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(processArgs)  #88 (line in Coconut source)


def _read_int(s: str, otherwise: int) -> int:  #114 (line in Coconut source)
    return int(s) if s.isdigit() else otherwise  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_int)  #114 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def processValue(parser: Mode[_coconut_typevar_A_1], args: _coconut.typing.Sequence[str]) -> _coconut_typevar_A_1:  #117 (line in Coconut source)
    """
    processValue :: Mode a -> [String] -> a
    -- (an error if they're wrong)
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(either)(error, ident, process(parser, args))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(processValue)  #117 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #126 (line in Coconut source)

@do  #125 (line in Coconut source)
async def processValueIO(parser: Mode[_coconut_typevar_A_2], args: _coconut.typing.Sequence[str]) -> IO[_coconut_typevar_A_2]:  #126 (line in Coconut source)
    """
    processValueIO :: Mode a -> [String] -> IO a
    """  #129 (line in Coconut source)
    _coconut_case_match_to_0 = process(parser, args)  #130 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #131 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #131 (line in Coconut source)
        _coconut_match_set_name_message = _coconut_sentinel  #131 (line in Coconut source)
        message = _coconut_sentinel  #131 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #131 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #131 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_0[0]  #131 (line in Coconut source)
            _coconut_case_match_check_0 = True  #131 (line in Coconut source)
    if _coconut_case_match_check_0:  #131 (line in Coconut source)
        message = _coconut_match_set_name_message  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
        await hPutStrLn(stderr, message)  #132 (line in Coconut source)
        return exitFailure  #133 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
        if TYPE_CHECKING:  #134 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_sentinel  #134 (line in Coconut source)
            value = _coconut_sentinel  #134 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #134 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #134 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_1[0]  #134 (line in Coconut source)
                _coconut_case_match_check_0 = True  #134 (line in Coconut source)
        if _coconut_case_match_check_0:  #134 (line in Coconut source)
            value = _coconut_match_set_name_value  #134 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
            return pure(value)  #135 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #130 (line in Coconut source)
                _coconut.match_already_handled()  #130 (line in Coconut source)
            else:  #130 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #130 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(processValueIO)  #125 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def flagHelpSimple(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_A_3]) -> Flag[_coconut_typevar_A_3]:  #138 (line in Coconut source)
    """
    flagHelpSimple :: (a -> a) -> Flag a
    -- --help and -?
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(flagNone)(["help", "?"], func, "Display help message")  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagHelpSimple)  #138 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def flagHelpFormat(func: _coconut.typing.Callable[[HelpFormat, TextFormat, _coconut_typevar_A_4], _coconut_typevar_A_4]) -> Flag[_coconut_typevar_A_4]:  #146 (line in Coconut source)
    """
    flagHelpFormat :: (HelpFormat -> TextFormat -> a -> a) -> Flag a
    -- --help and -?, with a format: --help=all, --help=html, --help=100
    """  #150 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def _coconut_where_update_0(s: str, x: _coconut_typevar_A_4) -> Either[str, _coconut_typevar_A_4]:  #154 (line in Coconut source)
        return _coconut_tail_call_of(_help_formats(s).__fmap__)(lambda formats: func(formats[0], formats[1], x))  #155 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_update_0, None, lambda: {"str": lambda: str, "_coconut_typevar_A_4": lambda: _coconut_typevar_A_4, "Either": lambda: Either})  #154 (line in Coconut source)


    return _coconut_tail_call_of(flagOpt("", ["help", "?"], _coconut_where_update_0, "", "Display help message")._replace)(  #151 (line in Coconut source)
        flagInfo=FlagOptRare(""))  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagHelpFormat)  #146 (line in Coconut source)


def _help_formats(s: str) -> Either[str, (_coconut.typing.Tuple[HelpFormat, TextFormat])]:  #158 (line in Coconut source)
    _coconut_where_start_0: Either[str, (_coconut.typing.Tuple[HelpFormat, TextFormat])] = Right(  #164 (line in Coconut source)
        (HelpFormatDefault(), defaultWrap))  #165 (line in Coconut source)


    return reduce(  #159 (line in Coconut source)
        lambda so_far, word: so_far.__bind__(_coconut_complex_partial(_help_format, {1: word}, 2, ())),  #160 (line in Coconut source)
        words(s.lower().replace(":", " ").replace(",", " ")), _coconut_where_start_0)  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_help_formats)  #158 (line in Coconut source)


if TYPE_CHECKING:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def _help_format(formats: (_coconut.typing.Tuple[HelpFormat, TextFormat]), word: str) -> Either[str, (_coconut.typing.Tuple[HelpFormat, TextFormat])]:  #169 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #174 (line in Coconut source)
        _coconut_case_item_0 = formats  #174 (line in Coconut source)
        if word == "all" and _coconut.bool():  #174 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #174 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #174 (line in Coconut source)
            _coconut_case_text_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)
            return Right((HelpFormatAll(), _coconut_case_text_0))  #174 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #175 (line in Coconut source)
        _coconut_case_item_1 = formats  #175 (line in Coconut source)
        if word == "one" and _coconut.bool():  #175 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #175 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #175 (line in Coconut source)
            _coconut_case_text_1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #175 (line in Coconut source)
            return Right((HelpFormatOne(), _coconut_case_text_1))  #175 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #176 (line in Coconut source)
        _coconut_case_item_2 = formats  #176 (line in Coconut source)
        if word == "def" and _coconut.bool():  #176 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #176 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #176 (line in Coconut source)
            _coconut_case_text_2 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #176 (line in Coconut source)
            return Right((HelpFormatDefault(), _coconut_case_text_2))  #176 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #177 (line in Coconut source)
        _coconut_case_item_3 = formats  #177 (line in Coconut source)
        if word == "html" and _coconut.bool():  #177 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #177 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #177 (line in Coconut source)
            _coconut_case_shape_0 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #177 (line in Coconut source)
            return Right((_coconut_case_shape_0, HTML()))  #177 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #178 (line in Coconut source)
        _coconut_case_item_4 = formats  #178 (line in Coconut source)
        if word == "text" and _coconut.bool():  #178 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #178 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #178 (line in Coconut source)
            _coconut_case_shape_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #178 (line in Coconut source)
            return Right((_coconut_case_shape_1, defaultWrap))  #178 (line in Coconut source)
        if word == "bash":  #179 (line in Coconut source)
            return Right((HelpFormatBash(), Wrap(1000000)))  #179 (line in Coconut source)
        if word == "zsh":  #180 (line in Coconut source)
            return Right((HelpFormatZsh(), Wrap(1000000)))  #180 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #181 (line in Coconut source)
        _coconut_case_item_5 = formats  #181 (line in Coconut source)
        if _coconut.bool():  #181 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #181 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #181 (line in Coconut source)
            _coconut_case_shape_2 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #181 (line in Coconut source)
            if word.isdigit():  #181 (line in Coconut source)
                return Right((_coconut_case_shape_2, Wrap(int(word))))  #181 (line in Coconut source)
        return Left("unrecognised help format, expected one of: all one def html text <NUMBER>")  #183 (line in Coconut source)


else:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    @_coconut_match_params('1 formats, word', {"formats": '(_coconut.typing.Tuple[HelpFormat, TextFormat])', "word": 'str', "return": 'Either[str, (_coconut.typing.Tuple[HelpFormat, TextFormat])]'})  #169 (line in Coconut source)
    def _help_format(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #169 (line in Coconut source)
        if not _coconut_match_check_0:  #174 (line in Coconut source)
            if _coconut_match_args_len == 2:  #174 (line in Coconut source)
                if _coconut_match_args[1] == "all":  #174 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #174 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #174 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_2[1]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                text = _coconut_match_set_name_text  #174 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #174 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, text), "all")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)

                return _coconut_tail_call_of(Right)((HelpFormatAll(), text))  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            if _coconut_match_args_len == 2:  #175 (line in Coconut source)
                if _coconut_match_args[1] == "one":  #175 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #175 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #175 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[1]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                text = _coconut_match_set_name_text  #175 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #175 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, text), "one")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)

                return _coconut_tail_call_of(Right)((HelpFormatOne(), text))  #175 (line in Coconut source)

        if not _coconut_match_check_0:  #176 (line in Coconut source)
            if _coconut_match_args_len == 2:  #176 (line in Coconut source)
                if _coconut_match_args[1] == "def":  #176 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #176 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #176 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_4[1]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_0 = True  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)
                text = _coconut_match_set_name_text  #176 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #176 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, text), "def")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)

                return _coconut_tail_call_of(Right)((HelpFormatDefault(), text))  #176 (line in Coconut source)

        if not _coconut_match_check_0:  #177 (line in Coconut source)
            if _coconut_match_args_len == 2:  #177 (line in Coconut source)
                if _coconut_match_args[1] == "html":  #177 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #177 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #177 (line in Coconut source)
                        _coconut_match_set_name_shape = _coconut_match_temp_5[0]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_0 = True  #177 (line in Coconut source)
            if _coconut_match_check_0:  #177 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #177 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #177 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((shape, _), "html")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)

                return _coconut_tail_call_of(Right)((shape, HTML()))  #177 (line in Coconut source)

        if not _coconut_match_check_0:  #178 (line in Coconut source)
            if _coconut_match_args_len == 2:  #178 (line in Coconut source)
                if _coconut_match_args[1] == "text":  #178 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #178 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #178 (line in Coconut source)
                        _coconut_match_set_name_shape = _coconut_match_temp_6[0]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_0 = True  #178 (line in Coconut source)
            if _coconut_match_check_0:  #178 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #178 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #178 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((shape, _), "text")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)

                return _coconut_tail_call_of(Right)((shape, defaultWrap))  #178 (line in Coconut source)

        if not _coconut_match_check_0:  #179 (line in Coconut source)
            if _coconut_match_args_len == 2:  #179 (line in Coconut source)
                if _coconut_match_args[1] == "bash":  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_match_check_0:  #179 (line in Coconut source)

                return _coconut_tail_call_of(Right)((HelpFormatBash(), Wrap(1000000)))  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #180 (line in Coconut source)
            if _coconut_match_args_len == 2:  #180 (line in Coconut source)
                if _coconut_match_args[1] == "zsh":  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_0 = True  #180 (line in Coconut source)
            if _coconut_match_check_0:  #180 (line in Coconut source)

                return _coconut_tail_call_of(Right)((HelpFormatZsh(), Wrap(1000000)))  #180 (line in Coconut source)

        if not _coconut_match_check_0:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("word" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #181 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("word")  #181 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #181 (line in Coconut source)
                    _coconut_match_set_name_shape = _coconut_match_temp_7[0]  #181 (line in Coconut source)
                    _coconut_match_set_name_word = _coconut_match_temp_8  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #181 (line in Coconut source)
                word = _coconut_match_set_name_word  #181 (line in Coconut source)
                if word.isdigit():  #181 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #181 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((shape, _), word if word.isdigit())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #181 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((shape, Wrap(int(word))))  #181 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut_match_check_0 = False  #181 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2:  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)

                return _coconut_tail_call_of(Left)("unrecognised help format, expected one of: all one def html text <NUMBER>")  #183 (line in Coconut source)



        if _coconut_match_check_0 is False:  #169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _help_format', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def flagVersion(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_A_5]) -> Flag[_coconut_typevar_A_5]:  #186 (line in Coconut source)
    """
    flagVersion :: (a -> a) -> Flag a
    -- --version and -V
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(flagNone)(["version", "V"], func, "Print version information")  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagVersion)  #186 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def flagNumericVersion(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]) -> Flag[_coconut_typevar_A_6]:  #194 (line in Coconut source)
    """
    flagNumericVersion :: (a -> a) -> Flag a
    -- --numeric-version
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(flagNone)(["numeric-version",], func, "Print just the version number")  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagNumericVersion)  #194 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #202 (line in Coconut source)

def flagsVerbosity(func: _coconut.typing.Callable[[Verbosity, _coconut_typevar_A_7], _coconut_typevar_A_7]) -> _coconut.typing.Sequence[Flag[_coconut_typevar_A_7]]:  #202 (line in Coconut source)
    """
    flagsVerbosity :: (Verbosity -> a -> a) -> [Flag a]
    -- --verbose and -v, --quiet and -q
    """  #206 (line in Coconut source)
    return [  #207 (line in Coconut source)
        flagNone(["verbose", "v"], _coconut_partial(func, Loud()), "Loud verbosity"),  #208 (line in Coconut source)
        flagNone(["quiet", "q"], _coconut_partial(func, Quiet()), "Quiet verbosity")]  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagsVerbosity)  #202 (line in Coconut source)


__all__ = [  #213 (line in Coconut source)
    "process",  #214 (line in Coconut source)
    "expandArgsAt",  #215 (line in Coconut source)
    "TextFormat",  #216 (line in Coconut source)
    "HTML",  #217 (line in Coconut source)
    "Wrap",  #218 (line in Coconut source)
    "defaultWrap",  #219 (line in Coconut source)
    "Complete",  #220 (line in Coconut source)
    "CompleteDir",  #221 (line in Coconut source)
    "CompleteFile",  #222 (line in Coconut source)
    "CompleteValue",  #223 (line in Coconut source)
    "complete",  #224 (line in Coconut source)
    "HelpFormat",  #225 (line in Coconut source)
    "HelpFormatAll",  #226 (line in Coconut source)
    "HelpFormatBash",  #227 (line in Coconut source)
    "HelpFormatDefault",  #228 (line in Coconut source)
    "HelpFormatOne",  #229 (line in Coconut source)
    "HelpFormatZsh",  #230 (line in Coconut source)
    "helpText",  #231 (line in Coconut source)
    "joinArgs",  #232 (line in Coconut source)
    "splitArgs",  #233 (line in Coconut source)
    "Arg",  #234 (line in Coconut source)
    "Flag",  #235 (line in Coconut source)
    "FlagInfo",  #236 (line in Coconut source)
    "FlagNone",  #237 (line in Coconut source)
    "FlagOpt",  #238 (line in Coconut source)
    "FlagOptRare",  #239 (line in Coconut source)
    "FlagReq",  #240 (line in Coconut source)
    "Group",  #241 (line in Coconut source)
    "Mode",  #242 (line in Coconut source)
    "Update",  #243 (line in Coconut source)
    "checkMode",  #244 (line in Coconut source)
    "flagArg",  #245 (line in Coconut source)
    "flagBool",  #246 (line in Coconut source)
    "flagNone",  #247 (line in Coconut source)
    "flagOpt",  #248 (line in Coconut source)
    "flagReq",  #249 (line in Coconut source)
    "fromFlagOpt",  #250 (line in Coconut source)
    "fromGroup",  #251 (line in Coconut source)
    "mode",  #252 (line in Coconut source)
    "modeEmpty",  #253 (line in Coconut source)
    "modeFlags",  #254 (line in Coconut source)
    "modeModes",  #255 (line in Coconut source)
    "modes",  #256 (line in Coconut source)
    "parseBool",  #257 (line in Coconut source)
    "remap",  #258 (line in Coconut source)
    "remap2",  #259 (line in Coconut source)
    "toGroup",  #260 (line in Coconut source)
    "processArgs",  #261 (line in Coconut source)
    "processValue",  #262 (line in Coconut source)
    "processValueIO",  #263 (line in Coconut source)
    "flagHelpSimple",  #264 (line in Coconut source)
    "flagHelpFormat",  #265 (line in Coconut source)
    "flagVersion",  #266 (line in Coconut source)
    "flagNumericVersion",  #267 (line in Coconut source)
    "flagsVerbosity"]  #268 (line in Coconut source)

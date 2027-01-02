#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x952ea46a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/System/Console/CmdArgs/Explicit/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Explicit (from the cmdargs package): command lines as
values, which say what each flag and argument does to a value.

    from prelude.System.Console.CmdArgs.Explicit import *
    from prelude import operator >>>=

    def put(name: str, s: str, found: (str; str)[]) -> Either[str, (str; str)[]] =
        Right([*found, (name, s)])

    greeter = mode("greeter", [], "Greets people", flagArg(put$("file"), "FILE"), [
        flagOpt("world", ["hello", "h"], put$("hello"), "WHO", "Who to greet"),
        flagReq(["greeting", "g"], put$("greeting"), "MSG", "What to say"),
        flagHelpSimple(found => [*found, ("help", "")]),
    ])

    process(greeter, ["--hello=you", "-g", "hi"]) == Right([
        ("hello", "you"), ("greeting", "hi")
    ])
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from prelude.base.do_notation import do  #26 (line in Coconut source)
from prelude.base.io import IO  #27 (line in Coconut source)
from prelude.base.io import putStr  #27 (line in Coconut source)
from prelude.base.classes import pure  #28 (line in Coconut source)
from prelude.base.show import show  #29 (line in Coconut source)
from prelude.base.types import Either  #30 (line in Coconut source)
from prelude.base.types import Left  #30 (line in Coconut source)
from prelude.base.types import Right  #30 (line in Coconut source)
from prelude.base.types import either  #30 (line in Coconut source)
from prelude.base.types import error  #30 (line in Coconut source)
from prelude.Data.List import unlines  #31 (line in Coconut source)
from prelude.Data.List import words  #31 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import Complete  #32 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import CompleteDir  #32 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import CompleteFile  #32 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import CompleteValue  #32 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Complete import complete  #32 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.ExpandArgsAt import expandArgsAt  #39 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormat  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormatAll  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormatBash  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormatDefault  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormatOne  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormatZsh  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import helpText  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Process import process  #49 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.SplitJoin import joinArgs  #50 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.SplitJoin import splitArgs  #50 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Arg  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Flag  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagInfo  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagNone  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagOpt  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagOptRare  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagReq  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Group  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Mode  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Update  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import checkMode  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagArg  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagBool  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagNone  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagOpt  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagReq  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import fromFlagOpt  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import fromGroup  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import mode  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeEmpty  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeFlags  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeModes  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modes  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import parseBool  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import remap  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import remap2  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import toGroup  #54 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import HTML  #83 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import TextFormat  #83 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import Wrap  #83 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import defaultWrap  #83 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Loud  #84 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Quiet  #84 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Verbosity  #84 (line in Coconut source)
from prelude.System.Environment import getArgs  #85 (line in Coconut source)
from prelude.System.Environment import getEnvironment  #85 (line in Coconut source)
from prelude.System.Exit import exitFailure  #86 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #86 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #87 (line in Coconut source)
from prelude.System.IO import stderr  #87 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #91 (line in Coconut source)

@do  #90 (line in Coconut source)
@_coconut_lazy_annotated  #91 (line in Coconut source)
async def processArgs(parser: Mode[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #91 (line in Coconut source)
    """
    processArgs :: Mode a -> IO a
    -- the value of the program's own arguments. If they're wrong, it says why,
    --  and exits. Where there's a CMDARGS_COMPLETE, it's the index of an
    --  argument, whose completions are printed instead.
    """  #97 (line in Coconut source)
    environment = dict(await getEnvironment)  #98 (line in Coconut source)
    args = await getArgs  #99 (line in Coconut source)
    if "CMDARGS_COMPLETE" not in environment:  #100 (line in Coconut source)
        return processValueIO(  #101 (line in Coconut source)
            parser, (await expandArgsAt(args)) if parser.modeExpandAt else args)  #102 (line in Coconut source)
    index = _read_int(environment["CMDARGS_COMPLETE"], len(args) - 1)  #104 (line in Coconut source)
    position = _read_int(  #105 (line in Coconut source)
        environment.get("CMDARGS_COMPLETE_POS", ""),  #106 (line in Coconut source)
        len(args[index]) if 0 <= index < len(args) else 0)  #107 (line in Coconut source)
    found = complete(  #109 (line in Coconut source)
        parser, [word for arg in args for word in words(arg)], (index, position))  #110 (line in Coconut source)
    await putStr(unlines([*map(show, found), ""]))  #112 (line in Coconut source)
    return exitSuccess  #113 (line in Coconut source)



def _read_int(s: str, otherwise: int) -> int:  #116 (line in Coconut source)
    return int(s) if s.isdigit() else otherwise  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_int)  #116 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def processValue(parser: Mode[_coconut_typevar_A_1], args: _coconut.typing.Sequence[str]) -> _coconut_typevar_A_1:  #119 (line in Coconut source)
    """
    processValue :: Mode a -> [String] -> a
    -- (an error if they're wrong)
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(either)(error, ident, process(parser, args))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(processValue)  #119 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #128 (line in Coconut source)

@do  #127 (line in Coconut source)
@_coconut_lazy_annotated  #128 (line in Coconut source)
async def processValueIO(parser: Mode[_coconut_typevar_A_2], args: _coconut.typing.Sequence[str]) -> IO[_coconut_typevar_A_2]:  #128 (line in Coconut source)
    """
    processValueIO :: Mode a -> [String] -> IO a
    """  #131 (line in Coconut source)
    _coconut_case_match_to_0 = process(parser, args)  #132 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #133 (line in Coconut source)
        _coconut_match_set_name_message = _coconut.unmatched  #133 (line in Coconut source)
        message = _coconut.unmatched  #133 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #133 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #133 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_0[0]  #133 (line in Coconut source)
            _coconut_case_match_check_0 = True  #133 (line in Coconut source)
    if _coconut_case_match_check_0:  #133 (line in Coconut source)
        message = _coconut_match_set_name_message  #133 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
        await hPutStrLn(stderr, message)  #134 (line in Coconut source)
        return exitFailure  #135 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #136 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #136 (line in Coconut source)
            value = _coconut.unmatched  #136 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #136 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #136 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_1[0]  #136 (line in Coconut source)
                _coconut_case_match_check_0 = True  #136 (line in Coconut source)
        if _coconut_case_match_check_0:  #136 (line in Coconut source)
            value = _coconut_match_set_name_value  #136 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #136 (line in Coconut source)
            return pure(value)  #137 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #132 (line in Coconut source)
                _coconut.match_already_handled()  #132 (line in Coconut source)
            else:  #132 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #132 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #132 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def flagHelpSimple(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_A_3]) -> Flag[_coconut_typevar_A_3]:  #140 (line in Coconut source)
    """
    flagHelpSimple :: (a -> a) -> Flag a
    -- --help and -?
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(flagNone)(["help", "?"], func, "Display help message")  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagHelpSimple)  #140 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def flagHelpFormat(func: _coconut.typing.Callable[[HelpFormat, TextFormat, _coconut_typevar_A_4], _coconut_typevar_A_4]) -> Flag[_coconut_typevar_A_4]:  #148 (line in Coconut source)
    """
    flagHelpFormat :: (HelpFormat -> TextFormat -> a -> a) -> Flag a
    -- --help and -?, with a format: --help=all, --help=html, --help=100
    """  #152 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def _coconut_where_update_0(s: str, x: _coconut_typevar_A_4) -> Either[str, _coconut_typevar_A_4]:  #156 (line in Coconut source)
        return _coconut_tail_call_of(_help_formats(s).__fmap__)(lambda formats: func(formats[0], formats[1], x))  #157 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_update_0, None, lambda: {"str": lambda: str, "_coconut_typevar_A_4": lambda: _coconut_typevar_A_4, "Either": lambda: Either})  #156 (line in Coconut source)


    return _coconut_tail_call_of(flagOpt("", ["help", "?"], _coconut_where_update_0, "", "Display help message")._replace)(  #153 (line in Coconut source)
        flagInfo=FlagOptRare(""))  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagHelpFormat)  #148 (line in Coconut source)


def _help_formats(s: str) -> Either[str, (_coconut.typing.Tuple[HelpFormat, TextFormat])]:  #160 (line in Coconut source)
    _coconut_where_start_0: Either[str, (_coconut.typing.Tuple[HelpFormat, TextFormat])] = Right(  #166 (line in Coconut source)
        (HelpFormatDefault(), defaultWrap))  #167 (line in Coconut source)


    return reduce(  #161 (line in Coconut source)
        lambda so_far, word: so_far.__bind__(_coconut_complex_partial(_help_format, {1: word}, 2, ())),  #162 (line in Coconut source)
        words(s.lower().replace(":", " ").replace(",", " ")), _coconut_where_start_0)  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_help_formats)  #160 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _help_format(formats: (_coconut.typing.Tuple[HelpFormat, TextFormat]), word: str) -> Either[str, (_coconut.typing.Tuple[HelpFormat, TextFormat])]:  #171 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #176 (line in Coconut source)
        _coconut_case_item_0 = formats  #176 (line in Coconut source)
        if word == "all" and _coconut.bool():  #176 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #176 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #176 (line in Coconut source)
            _coconut_case_text_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #176 (line in Coconut source)
            return Right((HelpFormatAll(), _coconut_case_text_0))  #176 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #177 (line in Coconut source)
        _coconut_case_item_1 = formats  #177 (line in Coconut source)
        if word == "one" and _coconut.bool():  #177 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #177 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #177 (line in Coconut source)
            _coconut_case_text_1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #177 (line in Coconut source)
            return Right((HelpFormatOne(), _coconut_case_text_1))  #177 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #178 (line in Coconut source)
        _coconut_case_item_2 = formats  #178 (line in Coconut source)
        if word == "def" and _coconut.bool():  #178 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #178 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #178 (line in Coconut source)
            _coconut_case_text_2 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #178 (line in Coconut source)
            return Right((HelpFormatDefault(), _coconut_case_text_2))  #178 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #179 (line in Coconut source)
        _coconut_case_item_3 = formats  #179 (line in Coconut source)
        if word == "html" and _coconut.bool():  #179 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #179 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #179 (line in Coconut source)
            _coconut_case_shape_0 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
            return Right((_coconut_case_shape_0, HTML()))  #179 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #180 (line in Coconut source)
        _coconut_case_item_4 = formats  #180 (line in Coconut source)
        if word == "text" and _coconut.bool():  #180 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #180 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #180 (line in Coconut source)
            _coconut_case_shape_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #180 (line in Coconut source)
            return Right((_coconut_case_shape_1, defaultWrap))  #180 (line in Coconut source)
        if word == "bash":  #181 (line in Coconut source)
            return Right((HelpFormatBash(), Wrap(1000000)))  #181 (line in Coconut source)
        if word == "zsh":  #182 (line in Coconut source)
            return Right((HelpFormatZsh(), Wrap(1000000)))  #182 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((formats,)))  #183 (line in Coconut source)
        _coconut_case_item_5 = formats  #183 (line in Coconut source)
        if _coconut.bool():  #183 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #183 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #183 (line in Coconut source)
            _coconut_case_shape_2 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #183 (line in Coconut source)
            if word.isdigit():  #183 (line in Coconut source)
                return Right((_coconut_case_shape_2, Wrap(int(word))))  #183 (line in Coconut source)
        return Left("unrecognised help format, expected one of: all one def html text <NUMBER>")  #185 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('1 formats, word', {"formats": '(_coconut.typing.Tuple[HelpFormat, TextFormat])', "word": 'str', "return": 'Either[str, (_coconut.typing.Tuple[HelpFormat, TextFormat])]'})  #171 (line in Coconut source)
    def _help_format(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
        if not _coconut_match_check_0:  #176 (line in Coconut source)
            if _coconut_match_args_len == 2:  #176 (line in Coconut source)
                if _coconut_match_args[1] == "all":  #176 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #176 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #176 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_2[1]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_0 = True  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)
                text = _coconut_match_set_name_text  #176 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #176 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, text), "all")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)

                return _coconut_tail_call_of(Right)((HelpFormatAll(), text))  #176 (line in Coconut source)

        if not _coconut_match_check_0:  #177 (line in Coconut source)
            if _coconut_match_args_len == 2:  #177 (line in Coconut source)
                if _coconut_match_args[1] == "one":  #177 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #177 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #177 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[1]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_0 = True  #177 (line in Coconut source)
            if _coconut_match_check_0:  #177 (line in Coconut source)
                text = _coconut_match_set_name_text  #177 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #177 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, text), "one")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)

                return _coconut_tail_call_of(Right)((HelpFormatOne(), text))  #177 (line in Coconut source)

        if not _coconut_match_check_0:  #178 (line in Coconut source)
            if _coconut_match_args_len == 2:  #178 (line in Coconut source)
                if _coconut_match_args[1] == "def":  #178 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #178 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #178 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_4[1]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_0 = True  #178 (line in Coconut source)
            if _coconut_match_check_0:  #178 (line in Coconut source)
                text = _coconut_match_set_name_text  #178 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #178 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, text), "def")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)

                return _coconut_tail_call_of(Right)((HelpFormatDefault(), text))  #178 (line in Coconut source)

        if not _coconut_match_check_0:  #179 (line in Coconut source)
            if _coconut_match_args_len == 2:  #179 (line in Coconut source)
                if _coconut_match_args[1] == "html":  #179 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #179 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #179 (line in Coconut source)
                        _coconut_match_set_name_shape = _coconut_match_temp_5[0]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_match_check_0:  #179 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #179 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #179 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((shape, _), "html")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)

                return _coconut_tail_call_of(Right)((shape, HTML()))  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #180 (line in Coconut source)
            if _coconut_match_args_len == 2:  #180 (line in Coconut source)
                if _coconut_match_args[1] == "text":  #180 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #180 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2):  #180 (line in Coconut source)
                        _coconut_match_set_name_shape = _coconut_match_temp_6[0]  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_0 = True  #180 (line in Coconut source)
            if _coconut_match_check_0:  #180 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #180 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #180 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((shape, _), "text")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)

                return _coconut_tail_call_of(Right)((shape, defaultWrap))  #180 (line in Coconut source)

        if not _coconut_match_check_0:  #181 (line in Coconut source)
            if _coconut_match_args_len == 2:  #181 (line in Coconut source)
                if _coconut_match_args[1] == "bash":  #181 (line in Coconut source)
                    if not _coconut_match_kwargs:  #181 (line in Coconut source)
                        _coconut_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)

                return _coconut_tail_call_of(Right)((HelpFormatBash(), Wrap(1000000)))  #181 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            if _coconut_match_args_len == 2:  #182 (line in Coconut source)
                if _coconut_match_args[1] == "zsh":  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)

                return _coconut_tail_call_of(Right)((HelpFormatZsh(), Wrap(1000000)))  #182 (line in Coconut source)

        if not _coconut_match_check_0:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("word" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #183 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("word")  #183 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #183 (line in Coconut source)
                    _coconut_match_set_name_shape = _coconut_match_temp_7[0]  #183 (line in Coconut source)
                    _coconut_match_set_name_word = _coconut_match_temp_8  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_match_check_0:  #183 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #183 (line in Coconut source)
                word = _coconut_match_set_name_word  #183 (line in Coconut source)
                if word.isdigit():  #183 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #183 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((shape, _), word if word.isdigit())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #183 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((shape, Wrap(int(word))))  #183 (line in Coconut source)
                else:  #183 (line in Coconut source)
                    _coconut_match_check_0 = False  #183 (line in Coconut source)

        if not _coconut_match_check_0:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 2:  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_0 = True  #184 (line in Coconut source)
            if _coconut_match_check_0:  #184 (line in Coconut source)

                return _coconut_tail_call_of(Left)("unrecognised help format, expected one of: all one def html text <NUMBER>")  #185 (line in Coconut source)



        if _coconut_match_check_0 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _help_format', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def flagVersion(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_A_5]) -> Flag[_coconut_typevar_A_5]:  #188 (line in Coconut source)
    """
    flagVersion :: (a -> a) -> Flag a
    -- --version and -V
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(flagNone)(["version", "V"], func, "Print version information")  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagVersion)  #188 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #196 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def flagNumericVersion(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]) -> Flag[_coconut_typevar_A_6]:  #196 (line in Coconut source)
    """
    flagNumericVersion :: (a -> a) -> Flag a
    -- --numeric-version
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(flagNone)(["numeric-version",], func, "Print just the version number")  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagNumericVersion)  #196 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #204 (line in Coconut source)

def flagsVerbosity(func: _coconut.typing.Callable[[Verbosity, _coconut_typevar_A_7], _coconut_typevar_A_7]) -> _coconut.typing.Sequence[Flag[_coconut_typevar_A_7]]:  #204 (line in Coconut source)
    """
    flagsVerbosity :: (Verbosity -> a -> a) -> [Flag a]
    -- --verbose and -v, --quiet and -q
    """  #208 (line in Coconut source)
    return [  #209 (line in Coconut source)
        flagNone(["verbose", "v"], _coconut_partial(func, Loud()), "Loud verbosity"),  #210 (line in Coconut source)
        flagNone(["quiet", "q"], _coconut_partial(func, Quiet()), "Quiet verbosity")]  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flagsVerbosity)  #204 (line in Coconut source)


__all__ = [  #215 (line in Coconut source)
    "process",  #216 (line in Coconut source)
    "expandArgsAt",  #217 (line in Coconut source)
    "TextFormat",  #218 (line in Coconut source)
    "HTML",  #219 (line in Coconut source)
    "Wrap",  #220 (line in Coconut source)
    "defaultWrap",  #221 (line in Coconut source)
    "Complete",  #222 (line in Coconut source)
    "CompleteDir",  #223 (line in Coconut source)
    "CompleteFile",  #224 (line in Coconut source)
    "CompleteValue",  #225 (line in Coconut source)
    "complete",  #226 (line in Coconut source)
    "HelpFormat",  #227 (line in Coconut source)
    "HelpFormatAll",  #228 (line in Coconut source)
    "HelpFormatBash",  #229 (line in Coconut source)
    "HelpFormatDefault",  #230 (line in Coconut source)
    "HelpFormatOne",  #231 (line in Coconut source)
    "HelpFormatZsh",  #232 (line in Coconut source)
    "helpText",  #233 (line in Coconut source)
    "joinArgs",  #234 (line in Coconut source)
    "splitArgs",  #235 (line in Coconut source)
    "Arg",  #236 (line in Coconut source)
    "Flag",  #237 (line in Coconut source)
    "FlagInfo",  #238 (line in Coconut source)
    "FlagNone",  #239 (line in Coconut source)
    "FlagOpt",  #240 (line in Coconut source)
    "FlagOptRare",  #241 (line in Coconut source)
    "FlagReq",  #242 (line in Coconut source)
    "Group",  #243 (line in Coconut source)
    "Mode",  #244 (line in Coconut source)
    "Update",  #245 (line in Coconut source)
    "checkMode",  #246 (line in Coconut source)
    "flagArg",  #247 (line in Coconut source)
    "flagBool",  #248 (line in Coconut source)
    "flagNone",  #249 (line in Coconut source)
    "flagOpt",  #250 (line in Coconut source)
    "flagReq",  #251 (line in Coconut source)
    "fromFlagOpt",  #252 (line in Coconut source)
    "fromGroup",  #253 (line in Coconut source)
    "mode",  #254 (line in Coconut source)
    "modeEmpty",  #255 (line in Coconut source)
    "modeFlags",  #256 (line in Coconut source)
    "modeModes",  #257 (line in Coconut source)
    "modes",  #258 (line in Coconut source)
    "parseBool",  #259 (line in Coconut source)
    "remap",  #260 (line in Coconut source)
    "remap2",  #261 (line in Coconut source)
    "toGroup",  #262 (line in Coconut source)
    "processArgs",  #263 (line in Coconut source)
    "processValue",  #264 (line in Coconut source)
    "processValueIO",  #265 (line in Coconut source)
    "flagHelpSimple",  #266 (line in Coconut source)
    "flagHelpFormat",  #267 (line in Coconut source)
    "flagVersion",  #268 (line in Coconut source)
    "flagNumericVersion",  #269 (line in Coconut source)
    "flagsVerbosity"]  #270 (line in Coconut source)

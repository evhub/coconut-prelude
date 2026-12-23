#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8fe5a6fc

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Turtle/Options.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Turtle.Options (from the turtle package): simple parsers of a script's
arguments, which are Options.Applicative's Parsers:

    options("Greets somebody", liftA2((,), optText("name", "n"), argInt("times")))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.classes import liftIO  #10 (line in Coconut source)
from prelude.base.classes import mappend  #10 (line in Coconut source)
from prelude.base.classes import mconcat  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Options.Applicative import Parser  #13 (line in Coconut source)
from prelude.Options.Applicative import ReadM  #13 (line in Coconut source)
from prelude.Options.Applicative import ShowHelpText  #13 (line in Coconut source)
from prelude.Options.Applicative import customExecParser  #13 (line in Coconut source)
from prelude.Options.Applicative import header  #13 (line in Coconut source)
from prelude.Options.Applicative import helper  #13 (line in Coconut source)
from prelude.Options.Applicative import hsubparser  #13 (line in Coconut source)
from prelude.Options.Applicative import prefs  #13 (line in Coconut source)
from prelude.Options.Applicative import progDesc  #13 (line in Coconut source)
from prelude.Options.Applicative import readerAbort  #13 (line in Coconut source)
from prelude.Options.Applicative import readerAsk  #13 (line in Coconut source)
from prelude.Options.Applicative import showHelpOnEmpty  #13 (line in Coconut source)
from prelude.Options.Applicative import showHelpOnError  #13 (line in Coconut source)
from prelude.Options.Applicative.Builder import Mod  #17 (line in Coconut source)
from prelude.Text.Read import readMaybe  #18 (line in Coconut source)
from prelude.Turtle.Line import Line  #19 (line in Coconut source)
from prelude.Turtle.Line import textToLine  #19 (line in Coconut source)
import prelude.Options.Applicative as _O  #20 (line in Coconut source)


#: newtype ArgName, which is upper case where the help is about its value
if TYPE_CHECKING:  #24 (line in Coconut source)
    ArgName = _coconut.TypeAliasType("ArgName", 'str')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    ArgName = _coconut_type_alias('ArgName', 'str', _coconut.globals())  #24 (line in Coconut source)

#: newtype CommandName
if TYPE_CHECKING:  #26 (line in Coconut source)
    CommandName = _coconut.TypeAliasType("CommandName", 'str')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    CommandName = _coconut_type_alias('CommandName', 'str', _coconut.globals())  #26 (line in Coconut source)

#: type ShortName = Char
if TYPE_CHECKING:  #28 (line in Coconut source)
    ShortName = _coconut.TypeAliasType("ShortName", 'str')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    ShortName = _coconut_type_alias('ShortName', 'str', _coconut.globals())  #28 (line in Coconut source)

#: newtype Description
if TYPE_CHECKING:  #30 (line in Coconut source)
    Description = _coconut.TypeAliasType("Description", 'str')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    Description = _coconut_type_alias('Description', 'str', _coconut.globals())  #30 (line in Coconut source)

#: newtype Header
if TYPE_CHECKING:  #32 (line in Coconut source)
    Header = _coconut.TypeAliasType("Header", 'str')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    Header = _coconut_type_alias('Header', 'str', _coconut.globals())  #32 (line in Coconut source)

#: newtype Footer
if TYPE_CHECKING:  #34 (line in Coconut source)
    Footer = _coconut.TypeAliasType("Footer", 'str')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    Footer = _coconut_type_alias('Footer', 'str', _coconut.globals())  #34 (line in Coconut source)

#: type Version = Text
if TYPE_CHECKING:  #36 (line in Coconut source)
    Version = _coconut.TypeAliasType("Version", 'str')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    Version = _coconut_type_alias('Version', 'str', _coconut.globals())  #36 (line in Coconut source)

#: newtype HelpMessage
if TYPE_CHECKING:  #38 (line in Coconut source)
    HelpMessage = _coconut.TypeAliasType("HelpMessage", 'str')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    HelpMessage = _coconut_type_alias('HelpMessage', 'str', _coconut.globals())  #38 (line in Coconut source)



_prefs = prefs((mappend)(showHelpOnError, showHelpOnEmpty))  #41 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def options(desc: Description, parser: Parser[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #44 (line in Coconut source)
    """
    options :: MonadIO io => Description -> Parser a -> io a
    -- parses the program's arguments, or shows its help and exits
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(customExecParser(_prefs, _O.info(helper.__ap__(parser), header(desc))))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(options)  #44 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def optionsExt(head: Header, foot: Footer, desc: Description, version: Version, parser: Parser[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #52 (line in Coconut source)
    """
    optionsExt :: MonadIO io => Header -> Footer -> Description -> Version -> Parser a -> io a
    -- with a --version too
    """  #56 (line in Coconut source)
    _coconut_where_version_option_0 = _O.infoOption(version, (mappend)(_O.long("version"), _O.help("Show version")))  #60 (line in Coconut source)


    return _coconut_tail_call_of(liftIO)(customExecParser(_prefs, _O.info(  #57 (line in Coconut source)
        helper.__ap__(_coconut_where_version_option_0.__ap__(parser)), mconcat([header(head), _O.footer(foot), progDesc(desc)]))))  #58 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionsExt)  #52 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def _reader(parse: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_2]]) -> ReadM[_coconut_typevar_A_2]:  #63 (line in Coconut source)
    return _coconut_tail_call_of(readerAsk.__bind__)(lambda text: _maybe_read(parse(text)))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reader)  #63 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def _maybe_read(found: Maybe[_coconut_typevar_A_3]) -> ReadM[_coconut_typevar_A_3]:  #67 (line in Coconut source)
    if (isinstance)(found, Just):  #68 (line in Coconut source)
        return _coconut_tail_call_of(ReadM.__pure__)(found.x)  #68 (line in Coconut source)
    return _coconut_tail_call_of(readerAbort)(ShowHelpText(nothing))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_read)  #67 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _described(message: _coconut.typing.Optional[HelpMessage], *mods: Mod) -> Mod:  #71 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([*mods, *(() if message is None else (_O.help(message),))])  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #71 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def switch(name: ArgName, short: ShortName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[bool]:  #75 (line in Coconut source)
    """switch :: ArgName -> ShortName -> Optional HelpMessage -> Parser Bool"""  #76 (line in Coconut source)
    return _coconut_tail_call_of(_O.switch)(_described(message, _O.long(name), _O.short(short)))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switch)  #75 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #80 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def opt(parse: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_4]], name: ArgName, short: ShortName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[_coconut_typevar_A_4]:  #80 (line in Coconut source)
    """opt :: (Text -> Maybe a) -> ArgName -> ShortName -> Optional HelpMessage -> Parser a"""  #81 (line in Coconut source)
    return _coconut_tail_call_of(_O.option)(_reader(parse), _described(message, _O.metavar(name.upper()), _O.long(name), _O.short(short)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opt)  #80 (line in Coconut source)


def _reading(typ: T.Any) -> (_coconut.typing.Callable[[str], Maybe[T.Any]]):  #85 (line in Coconut source)
    return lambda text: readMaybe(text, typ)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading)  #85 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def optRead(typ: T.Any, name: ArgName, short: ShortName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[T.Any]:  #88 (line in Coconut source)
    """optRead :: Read a => ArgName -> ShortName -> Optional HelpMessage -> Parser a -- after the type to read"""  #89 (line in Coconut source)
    return _coconut_tail_call_of(opt)(_reading(typ), name, short, message)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optRead)  #88 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def optInt(name: ArgName, short: ShortName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[int]:  #93 (line in Coconut source)
    """optInt :: ArgName -> ShortName -> Optional HelpMessage -> Parser Int"""  #94 (line in Coconut source)
    return _coconut_tail_call_of(optRead)(int, name, short, message)  #95 (line in Coconut source)


#: optInteger :: ArgName -> ShortName -> Optional HelpMessage -> Parser Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(optInt)  #93 (line in Coconut source)


optInteger = optInt  #99 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def optDouble(name: ArgName, short: ShortName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[float]:  #102 (line in Coconut source)
    """optDouble :: ArgName -> ShortName -> Optional HelpMessage -> Parser Double"""  #103 (line in Coconut source)
    return _coconut_tail_call_of(optRead)(float, name, short, message)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optDouble)  #102 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def optText(name: ArgName, short: ShortName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[str]:  #107 (line in Coconut source)
    """optText :: ArgName -> ShortName -> Optional HelpMessage -> Parser Text"""  #108 (line in Coconut source)
    return _coconut_tail_call_of(opt)(Just, name, short, message)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optText)  #107 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def optLine(name: ArgName, short: ShortName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[Line]:  #112 (line in Coconut source)
    """optLine :: ArgName -> ShortName -> Optional HelpMessage -> Parser Line"""  #113 (line in Coconut source)
    return _coconut_tail_call_of(opt)(textToLine, name, short, message)  #114 (line in Coconut source)


#: optPath :: ArgName -> ShortName -> Optional HelpMessage -> Parser FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(optLine)  #112 (line in Coconut source)


optPath = optText  #118 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def arg(parse: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_5]], name: ArgName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[_coconut_typevar_A_5]:  #121 (line in Coconut source)
    """arg :: (Text -> Maybe a) -> ArgName -> Optional HelpMessage -> Parser a"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(_O.argument)(_reader(parse), _described(message, _O.metavar(name.upper())))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arg)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def argRead(typ: T.Any, name: ArgName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[T.Any]:  #126 (line in Coconut source)
    """argRead :: Read a => ArgName -> Optional HelpMessage -> Parser a -- after the type to read"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(arg)(_reading(typ), name, message)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argRead)  #126 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def argInt(name: ArgName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[int]:  #131 (line in Coconut source)
    """argInt :: ArgName -> Optional HelpMessage -> Parser Int"""  #132 (line in Coconut source)
    return _coconut_tail_call_of(argRead)(int, name, message)  #133 (line in Coconut source)


#: argInteger :: ArgName -> Optional HelpMessage -> Parser Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(argInt)  #131 (line in Coconut source)


argInteger = argInt  #137 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def argDouble(name: ArgName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[float]:  #140 (line in Coconut source)
    """argDouble :: ArgName -> Optional HelpMessage -> Parser Double"""  #141 (line in Coconut source)
    return _coconut_tail_call_of(argRead)(float, name, message)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argDouble)  #140 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def argText(name: ArgName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[str]:  #145 (line in Coconut source)
    """argText :: ArgName -> Optional HelpMessage -> Parser Text"""  #146 (line in Coconut source)
    return _coconut_tail_call_of(arg)(Just, name, message)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argText)  #145 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def argLine(name: ArgName, message: _coconut.typing.Optional[HelpMessage]=None) -> Parser[Line]:  #150 (line in Coconut source)
    """argLine :: ArgName -> Optional HelpMessage -> Parser Line"""  #151 (line in Coconut source)
    return _coconut_tail_call_of(arg)(textToLine, name, message)  #152 (line in Coconut source)


#: argPath :: ArgName -> Optional HelpMessage -> Parser FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(argLine)  #150 (line in Coconut source)


argPath = argText  #156 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def subcommand(name: CommandName, desc: Description, parser: Parser[_coconut_typevar_A_6]) -> Parser[_coconut_typevar_A_6]:  #159 (line in Coconut source)
    """subcommand :: CommandName -> Description -> Parser a -> Parser a"""  #160 (line in Coconut source)
    return _coconut_tail_call_of(hsubparser)((mappend)(_O.command(name, _O.info(parser, progDesc(desc))), _O.metavar(name)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subcommand)  #159 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def subcommandGroup(  #164 (line in Coconut source)
    title: Description, commands: _coconut.typing.Iterable[(_coconut.typing.Tuple[CommandName, Description, Parser[T.Any]])]  #165 (line in Coconut source)
    ) -> Parser[T.Any]:  #166 (line in Coconut source)
    """subcommandGroup :: Description -> [(CommandName, Description, Parser a)] -> Parser a"""  #167 (line in Coconut source)
    _coconut_where_cmds_0 = list(commands)  #173 (line in Coconut source)


    return _coconut_tail_call_of(hsubparser)(mconcat([  #168 (line in Coconut source)
        _O.commandGroup(title),  #169 (line in Coconut source)
        *(_O.command(name, _O.info(parser, progDesc(desc))) for name, desc, parser in _coconut_where_cmds_0),  #170 (line in Coconut source)
        _O.metavar(" | ".join((name for name, _, _ in _coconut_where_cmds_0)))]))  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(subcommandGroup)  #164 (line in Coconut source)


__all__ = [  #176 (line in Coconut source)
    "options",  #177 (line in Coconut source)
    "optionsExt",  #178 (line in Coconut source)
    "switch",  #179 (line in Coconut source)
    "opt",  #180 (line in Coconut source)
    "optRead",  #181 (line in Coconut source)
    "optInt",  #182 (line in Coconut source)
    "optInteger",  #183 (line in Coconut source)
    "optDouble",  #184 (line in Coconut source)
    "optText",  #185 (line in Coconut source)
    "optLine",  #186 (line in Coconut source)
    "optPath",  #187 (line in Coconut source)
    "arg",  #188 (line in Coconut source)
    "argRead",  #189 (line in Coconut source)
    "argInt",  #190 (line in Coconut source)
    "argInteger",  #191 (line in Coconut source)
    "argDouble",  #192 (line in Coconut source)
    "argText",  #193 (line in Coconut source)
    "argLine",  #194 (line in Coconut source)
    "argPath",  #195 (line in Coconut source)
    "subcommand",  #196 (line in Coconut source)
    "subcommandGroup",  #197 (line in Coconut source)
    "ArgName",  #198 (line in Coconut source)
    "CommandName",  #199 (line in Coconut source)
    "ShortName",  #200 (line in Coconut source)
    "Description",  #201 (line in Coconut source)
    "HelpMessage"]  #202 (line in Coconut source)

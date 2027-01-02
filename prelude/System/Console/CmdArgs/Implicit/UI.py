#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5df6f431

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/System/Console/CmdArgs/Implicit/UI.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Implicit.UI (from the cmdargs package): the
annotations.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.show import show  #8 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import Ann  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import Explicit  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import FlagArgPos  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import FlagArgs  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import FlagOptional  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import FlagType  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import GroupName  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import Help  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import Ignore  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import ModeDefault  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import ModeHelpSuffix  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import Name  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import ProgHelpArg  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import ProgNoAtExpand  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import ProgProgram  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import ProgSummary  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import ProgVerbosity  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import ProgVerbosityArgs  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import ProgVersionArg  #9 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def opt(x: T.Any) -> Ann:  #32 (line in Coconut source)
    """
    opt :: (Show a, Typeable a) => a -> Ann
    -- a flag's value is optional, and is this if it's left out:
    --  "" & opt("world") can be given --hello or --hello=you
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(FlagOptional)(x if (_coconut.isinstance)(x, str) else show(x))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opt)  #32 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def typ(kind: str) -> Ann:  #41 (line in Coconut source)
    """
    typ :: String -> Ann
    -- what a flag's value is, in the help message: typ("NUM") for --jobs=NUM
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(FlagType)(kind)  #46 (line in Coconut source)


#: typFile :: Ann
if not TYPE_CHECKING: _coconut_lazy_annotate_def(typ)  #41 (line in Coconut source)


typFile: Ann = typ("FILE")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)

#: typDir :: Ann
typDir: Ann = typ("DIR")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def help(text: str) -> Ann:  #56 (line in Coconut source)
    """
    help :: String -> Ann
    -- a flag's, mode's, or program's
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(Help)(text)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(help)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def name(name_: str) -> Ann:  #64 (line in Coconut source)
    """
    name :: String -> Ann
    -- another name for a flag or mode, which is short if it has one letter.
    --  Those that a field or constructor has by itself are left out where they
    --  are the names of something else.
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(Name)(name_)  #71 (line in Coconut source)


#: args :: Ann -- a field has the arguments that aren't flags, or its last one
if not TYPE_CHECKING: _coconut_lazy_annotate_def(name)  #64 (line in Coconut source)


args: Ann = FlagArgs()  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def argPos(position: int) -> Ann:  #78 (line in Coconut source)
    """
    argPos :: Int -> Ann
    -- a field has the argument that isn't a flag at a position, from 0
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(FlagArgPos)(position)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argPos)  #78 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def groupname(name_: str) -> Ann:  #86 (line in Coconut source)
    """
    groupname :: String -> Ann
    -- a title in the help message, for a flag and those after it, or a mode
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(GroupName)(name_)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupname)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def details(lines: _coconut.typing.Sequence[str]) -> Ann:  #94 (line in Coconut source)
    """
    details :: [String] -> Ann
    -- lines at the end of a mode's help message
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(ModeHelpSuffix)(lines)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(details)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def summary(text: str) -> Ann:  #102 (line in Coconut source)
    """
    summary :: String -> Ann
    -- the program's name and version, which --help and --version show
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(ProgSummary)(text)  #107 (line in Coconut source)


#: auto :: Ann -- the mode that a program is in if it isn't given one
if not TYPE_CHECKING: _coconut_lazy_annotate_def(summary)  #102 (line in Coconut source)


auto: Ann = ModeDefault()  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def program(name_: str) -> Ann:  #114 (line in Coconut source)
    """
    program :: String -> Ann
    -- the program's name, or else it's the type's
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(ProgProgram)(name_)  #119 (line in Coconut source)


#: explicit :: Ann -- something has only the names that it's given
if not TYPE_CHECKING: _coconut_lazy_annotate_def(program)  #114 (line in Coconut source)


explicit: Ann = Explicit()  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)

#: ignore :: Ann -- leaves out a field, mode, or built-in flag
ignore: Ann = Ignore()  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)

#: verbosity :: Ann -- a program has --verbose and --quiet
verbosity: Ann = ProgVerbosity()  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def helpArg(anns: _coconut.typing.Sequence[Ann]) -> Ann:  #132 (line in Coconut source)
    """
    helpArg :: [Ann] -> Ann
    -- changes --help, with explicit, name, help, groupname, summary, or ignore
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(ProgHelpArg)(anns)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(helpArg)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def versionArg(anns: _coconut.typing.Sequence[Ann]) -> Ann:  #140 (line in Coconut source)
    """
    versionArg :: [Ann] -> Ann
    -- changes --version, as helpArg does --help
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(ProgVersionArg)(anns)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versionArg)  #140 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def verbosityArgs(loud: _coconut.typing.Sequence[Ann], quiet: _coconut.typing.Sequence[Ann]) -> Ann:  #148 (line in Coconut source)
    """
    verbosityArgs :: [Ann] -> [Ann] -> Ann
    -- adds --verbose and --quiet, and changes them
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(ProgVerbosityArgs)(loud, quiet)  #153 (line in Coconut source)


#: noAtExpand :: Ann -- arguments like @file aren't replaced with the file's lines
if not TYPE_CHECKING: _coconut_lazy_annotate_def(verbosityArgs)  #148 (line in Coconut source)


noAtExpand: Ann = ProgNoAtExpand()  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)


__all__ = [  #160 (line in Coconut source)
    "opt",  #161 (line in Coconut source)
    "typ",  #162 (line in Coconut source)
    "typFile",  #163 (line in Coconut source)
    "typDir",  #164 (line in Coconut source)
    "help",  #165 (line in Coconut source)
    "name",  #166 (line in Coconut source)
    "args",  #167 (line in Coconut source)
    "argPos",  #168 (line in Coconut source)
    "groupname",  #169 (line in Coconut source)
    "details",  #170 (line in Coconut source)
    "summary",  #171 (line in Coconut source)
    "auto",  #172 (line in Coconut source)
    "program",  #173 (line in Coconut source)
    "explicit",  #174 (line in Coconut source)
    "ignore",  #175 (line in Coconut source)
    "verbosity",  #176 (line in Coconut source)
    "helpArg",  #177 (line in Coconut source)
    "versionArg",  #178 (line in Coconut source)
    "verbosityArgs",  #179 (line in Coconut source)
    "noAtExpand"]  #180 (line in Coconut source)

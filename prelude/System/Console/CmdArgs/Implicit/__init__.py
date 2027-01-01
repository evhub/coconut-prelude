#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1916ae17

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/System/Console/CmdArgs/Implicit/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Implicit (from the cmdargs package): what
System.Console.CmdArgs has.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import putStr  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import processArgs  #12 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Mode  #13 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import Ann  #14 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import Many  #14 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import default  #14 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Ann import shared  #14 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Global import global_  #15 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Local import local  #16 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Type import CmdArgs  #17 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Type import cmdArgsHasValue  #17 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import argPos  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import args  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import auto  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import details  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import explicit  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import groupname  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import help  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import helpArg  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import ignore  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import name  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import noAtExpand  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import opt  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import program  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import summary  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import typ  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import typDir  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import typFile  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import verbosity  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import verbosityArgs  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.UI import versionArg  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Loud  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Normal  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Quiet  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Verbosity  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import getVerbosity  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import isLoud  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import isNormal  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import setVerbosity  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import whenLoud  #40 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import whenNormal  #40 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #52 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def cmdArgs(sample: _coconut_typevar_A_0) -> IO[_coconut_typevar_A_0]:  #55 (line in Coconut source)
    """
    cmdArgs :: Data a => a -> IO a
    -- the value of the program's arguments, given an annotated one whose fields
    --  have their defaults. It shows a help message or the version, and exits,
    --  if it's asked for them, and does what's wrong with the arguments
    --  otherwise.
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(cmdArgsRun)(cmdArgsMode(sample))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdArgs)  #55 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def cmdArgsMode(sample: _coconut_typevar_A_1) -> Mode[CmdArgs[_coconut_typevar_A_1]]:  #66 (line in Coconut source)
    """
    cmdArgsMode :: Data a => a -> Mode (CmdArgs a)
    -- a command line as a value of System.Console.CmdArgs.Explicit
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(global_)(local(sample))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdArgsMode)  #66 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def cmdArgsRun(mode: Mode[CmdArgs[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #74 (line in Coconut source)
    """
    cmdArgsRun :: Mode (CmdArgs a) -> IO a
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(processArgs(mode).__bind__)(cmdArgsApply)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdArgsRun)  #74 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #82 (line in Coconut source)

@do  #81 (line in Coconut source)
@_coconut_lazy_annotated  #82 (line in Coconut source)
async def cmdArgsApply(found: CmdArgs[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #82 (line in Coconut source)
    """
    cmdArgsApply :: CmdArgs a -> IO a
    -- shows a help message or version and exits, or sets the verbosity
    """  #86 (line in Coconut source)
    _coconut_case_match_to_0 = (found.cmdArgsHelp, found.cmdArgsVersion)  #87 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
    if TYPE_CHECKING:  #88 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #88 (line in Coconut source)
        _coconut_match_set_name_text = _coconut.unmatched  #88 (line in Coconut source)
        text = _coconut.unmatched  #88 (line in Coconut source)
    _coconut_case_match_check_0 = True  #88 (line in Coconut source)
    _coconut_match_temp_0 = False  #88 (line in Coconut source)
    _coconut_match_temp_1 = False  #88 (line in Coconut source)
    if _coconut_case_match_check_0:  #88 (line in Coconut source)
        _coconut_case_match_check_0 = False  #88 (line in Coconut source)
        if not _coconut_case_match_check_0:  #88 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #88 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0[0]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #88 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[0]  #88 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_case_match_check_0:  #88 (line in Coconut source)
                text = _coconut_match_set_name_text  #88 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #88 (line in Coconut source)
                _coconut_match_temp_0 = True  #88 (line in Coconut source)

        if not _coconut_case_match_check_0:  #88 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #88 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0[1]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #88 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[0]  #88 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_case_match_check_0:  #88 (line in Coconut source)
                text = _coconut_match_set_name_text  #88 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #88 (line in Coconut source)
                _coconut_match_temp_1 = True  #88 (line in Coconut source)

    if _coconut_case_match_check_0 and not TYPE_CHECKING and (_coconut_match_temp_0 or _coconut_match_temp_1):  #88 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(text), _) | (_, Just(text))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #88 (line in Coconut source)
        await putStr(text)  #89 (line in Coconut source)
        return exitSuccess  #90 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #91 (line in Coconut source)
        if TYPE_CHECKING:  #91 (line in Coconut source)
            assert not _coconut.isinstance(found.cmdArgsHelp, _coconut.unhandled_data_type(Just, 1)[0] or Just) and not _coconut.isinstance(found.cmdArgsVersion, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #91 (line in Coconut source)
        pass  #92 (line in Coconut source)
    _coconut_case_match_to_1 = found.cmdArgsVerbosity  #93 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #94 (line in Coconut source)
    if TYPE_CHECKING:  #94 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #94 (line in Coconut source)
        _coconut_match_set_name_level = _coconut.unmatched  #94 (line in Coconut source)
        level = _coconut.unmatched  #94 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #94 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #94 (line in Coconut source)
            _coconut_match_set_name_level = _coconut_match_temp_6[0]  #94 (line in Coconut source)
            _coconut_case_match_check_1 = True  #94 (line in Coconut source)
    if _coconut_case_match_check_1:  #94 (line in Coconut source)
        level = _coconut_match_set_name_level  #94 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #94 (line in Coconut source)
        await setVerbosity(level)  #95 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #96 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #96 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #96 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #96 (line in Coconut source)
                _coconut_case_match_check_1 = True  #96 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #96 (line in Coconut source)
            pass  #97 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #93 (line in Coconut source)
        if TYPE_CHECKING:  #93 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #93 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #93 (line in Coconut source)
                _coconut.match_already_handled()  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #93 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #93 (line in Coconut source)

    return pure(found.cmdArgsValue)  #98 (line in Coconut source)



_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #101 (line in Coconut source)

def modes(samples: _coconut.typing.Sequence[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #101 (line in Coconut source)
    """
    modes :: Data val => [val] -> val
    -- a program with a mode for each of these
    """  #105 (line in Coconut source)
    return T.cast(T.Any, Many(samples))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modes)  #101 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #109 (line in Coconut source)

def enum(choices: _coconut.typing.Sequence[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #109 (line in Coconut source)
    """
    enum :: Data val => [val] -> val
    -- a field with a flag for each of these values, the first of which it is
    --  by itself
    """  #114 (line in Coconut source)
    return T.cast(T.Any, Many(choices))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #109 (line in Coconut source)


__all__ = [  #118 (line in Coconut source)
    "Ann",  #119 (line in Coconut source)
    "default",  #120 (line in Coconut source)
    "shared",  #121 (line in Coconut source)
    "Mode",  #122 (line in Coconut source)
    "CmdArgs",  #123 (line in Coconut source)
    "cmdArgsHasValue",  #124 (line in Coconut source)
    "argPos",  #125 (line in Coconut source)
    "args",  #126 (line in Coconut source)
    "auto",  #127 (line in Coconut source)
    "details",  #128 (line in Coconut source)
    "explicit",  #129 (line in Coconut source)
    "groupname",  #130 (line in Coconut source)
    "help",  #131 (line in Coconut source)
    "helpArg",  #132 (line in Coconut source)
    "ignore",  #133 (line in Coconut source)
    "name",  #134 (line in Coconut source)
    "noAtExpand",  #135 (line in Coconut source)
    "opt",  #136 (line in Coconut source)
    "program",  #137 (line in Coconut source)
    "summary",  #138 (line in Coconut source)
    "typ",  #139 (line in Coconut source)
    "typDir",  #140 (line in Coconut source)
    "typFile",  #141 (line in Coconut source)
    "verbosity",  #142 (line in Coconut source)
    "verbosityArgs",  #143 (line in Coconut source)
    "versionArg",  #144 (line in Coconut source)
    "Loud",  #145 (line in Coconut source)
    "Normal",  #146 (line in Coconut source)
    "Quiet",  #147 (line in Coconut source)
    "Verbosity",  #148 (line in Coconut source)
    "getVerbosity",  #149 (line in Coconut source)
    "isLoud",  #150 (line in Coconut source)
    "isNormal",  #151 (line in Coconut source)
    "setVerbosity",  #152 (line in Coconut source)
    "whenLoud",  #153 (line in Coconut source)
    "whenNormal",  #154 (line in Coconut source)
    "cmdArgs",  #155 (line in Coconut source)
    "cmdArgsMode",  #156 (line in Coconut source)
    "cmdArgsRun",  #157 (line in Coconut source)
    "cmdArgsApply",  #158 (line in Coconut source)
    "modes",  #159 (line in Coconut source)
    "enum"]  #160 (line in Coconut source)

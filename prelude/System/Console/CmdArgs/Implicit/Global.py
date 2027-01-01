#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x40b0bcf6

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/System/Console/CmdArgs/Implicit/Global.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Implicit.Global (from the cmdargs package): puts what
the parts of a program say together, into its mode.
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

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.List import nub  #9 (line in Coconut source)
from prelude.Data.List import unlines  #9 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #10 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #10 (line in Coconut source)
from prelude.Data.Maybe import isJust  #10 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import flagHelpFormat  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import flagNumericVersion  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import flagVersion  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import flagsVerbosity  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import HelpFormat  #17 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Help import helpText  #17 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Flag  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Group  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Mode  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagArg  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import fromGroup  #18 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Local import ArgOf  #25 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Local import Builtin  #25 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Local import FlagOf  #25 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Local import ModeOf  #25 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Local import Prog  #25 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Local import err  #25 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Type import CmdArgs  #33 (line in Coconut source)
from prelude.System.Console.CmdArgs.Implicit.Type import cmdArgsHasValue  #33 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import TextFormat  #34 (line in Coconut source)
from prelude.System.Console.CmdArgs.Text import showText  #34 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Loud  #35 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Quiet  #35 (line in Coconut source)
from prelude.System.Console.CmdArgs.Verbosity import Verbosity  #35 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    _Mode = _coconut.TypeAliasType("_Mode", 'Mode[CmdArgs[T.Any]]')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _Mode = _coconut_type_alias('_Mode', 'Mode[CmdArgs[T.Any]]', _coconut.globals())  #37 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    _Flag = _coconut.TypeAliasType("_Flag", 'Flag[CmdArgs[T.Any]]')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _Flag = _coconut_type_alias('_Flag', 'Flag[CmdArgs[T.Any]]', _coconut.globals())  #38 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    _Result = _coconut.TypeAliasType("_Result", 'Either[str, CmdArgs[T.Any]]')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _Result = _coconut_type_alias('_Result', 'Either[str, CmdArgs[T.Any]]', _coconut.globals())  #39 (line in Coconut source)


_COMMON = "Common flags"  #41 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def global_(prog: Prog) -> _Mode:  #44 (line in Coconut source)
    """The mode of a program."""  #45 (line in Coconut source)
    _coconut_where_complete_0 = (  #52 (line in Coconut source)
        (_with_groups)(  #56 (line in Coconut source)
        (_with_names)(  #55 (line in Coconut source)
        (_with_builtins)(prog))))  #54 (line in Coconut source)


    return _coconut_tail_call_of((_with_reform))(  #46 (line in Coconut source)
        _coconut_where_complete_0, (_with_help)(  #49 (line in Coconut source)
        _coconut_where_complete_0, (_with_options)(prog,  #48 (line in Coconut source)
        _collapsed(_coconut_where_complete_0))))  #47 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(global_)  #44 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _with_options(prog: Prog, mode: _Mode) -> _Mode:  #60 (line in Coconut source)
    return _coconut_tail_call_of(mode._replace)(  #61 (line in Coconut source)
        modeExpandAt=not prog.noAtExpand,  #62 (line in Coconut source)
        modeGroupModes=mode.modeGroupModes.__fmap__(_coconut_partial(_with_options, prog)))  #63 (line in Coconut source)


# collapsing the flags and modes


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_options)  #60 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _collapsed(prog: Prog) -> _Mode:  #70 (line in Coconut source)
    modes = [(mode, _collapsed_mode(mode)) for mode in prog.modes]  #71 (line in Coconut source)
    _coconut_case_match_to_0 = modes  #72 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #73 (line in Coconut source)
        _coconut_match_set_name_only = _coconut.unmatched  #73 (line in Coconut source)
        only = _coconut.unmatched  #73 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #73 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #73 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #73 (line in Coconut source)
            _coconut_match_set_name_only = _coconut_match_temp_0[1]  #73 (line in Coconut source)
            _coconut_case_match_check_0 = True  #73 (line in Coconut source)
    if _coconut_case_match_check_0:  #73 (line in Coconut source)
        only = _coconut_match_set_name_only  #73 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #73 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(_, only)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #73 (line in Coconut source)
        return _coconut_tail_call_of(only._replace)(modeNames=[prog.program,])  #74 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #75 (line in Coconut source)
        pass  #76 (line in Coconut source)
    automatic = [mode for about, mode in modes if about.isDefault]  #77 (line in Coconut source)
    if len(automatic) > 1:  #78 (line in Coconut source)
        return _coconut_tail_call_of(err)("prog", "Multiple automatic modes")  #79 (line in Coconut source)
    outer = _default_mode(automatic[0]) if automatic else _no_mode(modes[0][1])  #80 (line in Coconut source)
    return _coconut_tail_call_of(outer._replace)(  #81 (line in Coconut source)
        modeNames=[prog.program,],  #82 (line in Coconut source)
        modeGroupModes=_grouped([(about.group, mode) for about, mode in modes]),  #83 (line in Coconut source)
        modeHelp=prog.about)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collapsed)  #70 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def _grouped(xs: _coconut.typing.Sequence[(_coconut.typing.Tuple[Maybe[str], _coconut_typevar_A_0])]) -> Group[_coconut_typevar_A_0]:  #88 (line in Coconut source)
    return _coconut_tail_call_of(Group)(  #89 (line in Coconut source)
        [x for group, x in xs if group == nothing], [], [  #90 (line in Coconut source)
            (name, [x for group, x in xs if group == Just(name)])  #93 (line in Coconut source)
            for name in nub(catMaybes([group for group, _ in xs]))])  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #88 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _no_mode(mode: _Mode) -> _Mode:  #99 (line in Coconut source)
    """What a program without a default mode does if it isn't given one."""  #100 (line in Coconut source)
    _coconut_where_common_0, _coconut_where___0 = _split_common(mode.modeGroupFlags)  #109 (line in Coconut source)


    return _coconut_tail_call_of(mode._replace)(  #101 (line in Coconut source)
        modeCheck=lambda x: Left("No mode given and no default mode") if cmdArgsHasValue(  #102 (line in Coconut source)
            x  #103 (line in Coconut source)
        ) else Right(x),  #104 (line in Coconut source)
        modeGroupFlags=Group([], [], [(_COMMON, _coconut_where_common_0),] if _coconut_where_common_0 else []),  #105 (line in Coconut source)
        modeArgs=([], nothing),  #106 (line in Coconut source)
        modeHelpSuffix=[])  #107 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_mode)  #99 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _default_mode(mode: _Mode) -> _Mode:  #112 (line in Coconut source)
    """A program's default mode, whose own flags are in the help of the mode itself."""  #113 (line in Coconut source)
    _coconut_where_common_1, _coconut_where_others_0 = _split_common(mode.modeGroupFlags)  #124 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_rest_0 = mode.modeArgs  #125 (line in Coconut source)


    return _coconut_tail_call_of(mode._replace)(  #114 (line in Coconut source)
        modeGroupFlags=Group(  #115 (line in Coconut source)
            [], fromGroup(_coconut_where_others_0), [(_COMMON, _coconut_where_common_1),] if _coconut_where_common_1 else []),  #116 (line in Coconut source)
        modeArgs=(  #118 (line in Coconut source)
            [arg._replace(argType="") for arg in _coconut_where_first_0],  #119 (line in Coconut source)
            _coconut_where_rest_0.__fmap__(((lambda _coconut_obj: _coconut_obj._replace(argType="")) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", argType="")))),  #120 (line in Coconut source)
        modeHelpSuffix=[])  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default_mode)  #112 (line in Coconut source)


def _split_common(flags: Group[_Flag]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_Flag], Group[_Flag]]):  #128 (line in Coconut source)
    return ([flag for name, these in flags.groupNamed if name == _COMMON for flag in these],  #129 (line in Coconut source)
        flags._replace(groupNamed=[  #130 (line in Coconut source)
            (name, these) for name, these in flags.groupNamed if name != _COMMON]))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_common)  #128 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _collapsed_mode(mode: ModeOf) -> _Mode:  #136 (line in Coconut source)
    _coconut_where_flags_0 = [  #138 (line in Coconut source)
        (part.group, part.flag) for part in mode.flags if (isinstance)(part, FlagOf)]  #139 (line in Coconut source)
    _coconut_where_args_0 = [part for part in mode.flags if (isinstance)(part, ArgOf)]  #141 (line in Coconut source)


    return _coconut_tail_call_of(_with_args)(_coconut_where_args_0, mode.mode._replace(modeGroupFlags=_grouped(_coconut_where_flags_0)))  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collapsed_mode)  #136 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _with_args(args: _coconut.typing.Sequence[ArgOf], mode: _Mode) -> _Mode:  #144 (line in Coconut source)
    """A mode with one argument that does what each of its own would."""  #145 (line in Coconut source)
    if not args:  #146 (line in Coconut source)
        return mode  #147 (line in Coconut source)
    ordered, rest = _in_order(args)  #148 (line in Coconut source)
    also = maybeToList(rest)  #149 (line in Coconut source)
    # (how many of them have to be there)
    least = max([0, *(  #151 (line in Coconut source)
        i + 1 for i, part in enumerate(ordered) if part.optional == nothing)])  #152 (line in Coconut source)

    @_coconut_tco  #155 (line in Coconut source)
    def given(part: ArgOf, s: str, found: CmdArgs[T.Any]) -> _Result:  #155 (line in Coconut source)
        return _coconut_tail_call_of(part.arg.argValue)(s, found)  #156 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(given, None, lambda: {"ArgOf": lambda: ArgOf, "str": lambda: str, "CmdArgs": lambda: CmdArgs, "T": lambda: T, "_Result": lambda: _Result})  #155 (line in Coconut source)


    @_coconut_tco  #158 (line in Coconut source)
    def check(found: CmdArgs[T.Any]) -> _Result:  #158 (line in Coconut source)
        seen = found.argsSeen  #159 (line in Coconut source)
        if not cmdArgsHasValue(found):  #160 (line in Coconut source)
            return _coconut_tail_call_of(Right)(found)  #161 (line in Coconut source)
        if seen < least:  #162 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"Requires at least {least} arguments, got {seen}")  #163 (line in Coconut source)
        # (the optional ones that weren't given)
        missing = [  #165 (line in Coconut source)
            *(part for part in also if part.optional and seen <= rest_at),  #166 (line in Coconut source)
            *ordered[seen:]]  #167 (line in Coconut source)
        return reduce(  #169 (line in Coconut source)
            lambda so_far, part: so_far.__bind__(  #170 (line in Coconut source)
                _coconut_partial(given, part, fromMaybe("", part.optional))),  #171 (line in Coconut source)
            missing,  #173 (line in Coconut source)
            Right(found))  #174 (line in Coconut source)

    # (where the first of the others goes)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"CmdArgs": lambda: CmdArgs, "T": lambda: T, "_Result": lambda: _Result})  #158 (line in Coconut source)


    rest_at = (  #178 (line in Coconut source)
        [i for i, part in enumerate(ordered) if part.position == nothing]  #179 (line in Coconut source)
        + [len(ordered),]  #180 (line in Coconut source)
        )[0]  #181 (line in Coconut source)

    @_coconut_tco  #183 (line in Coconut source)
    def update(s: str, found: CmdArgs[T.Any]) -> _Result:  #183 (line in Coconut source)
        seen = found.argsSeen  #184 (line in Coconut source)
        after = found._replace(argsSeen=seen + 1)  #185 (line in Coconut source)
        parts = [*ordered[seen:seen + 1], *also]  #186 (line in Coconut source)
        if parts:  #187 (line in Coconut source)
            return _coconut_tail_call_of(given)(parts[0], s, after)  #187 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"expected at most {len(ordered)}")  #188 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(update, None, lambda: {"str": lambda: str, "CmdArgs": lambda: CmdArgs, "T": lambda: T, "_Result": lambda: _Result})  #183 (line in Coconut source)


    kinds = [part.arg.argType for part in (*ordered, *also)]  #191 (line in Coconut source)
    return _coconut_tail_call_of(mode._replace)(  #192 (line in Coconut source)
        modeCheck=check,  #193 (line in Coconut source)
        modeArgs=([], Just(flagArg(update, " ".join([  #194 (line in Coconut source)
            *kinds[:least], *(f"[{kind}]" for kind in kinds[least:])])))))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_args)  #144 (line in Coconut source)


def _in_order(args: _coconut.typing.Sequence[ArgOf]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[ArgOf], Maybe[ArgOf]]):  #200 (line in Coconut source)
    """What each argument is for, and what any others are."""  #201 (line in Coconut source)
    _coconut_where_others_1 = [part for part in args if part.position == nothing]  #203 (line in Coconut source)
    _coconut_where_placed_0 = sorted([  #204 (line in Coconut source)
            (part.position.x, part)  #206 (line in Coconut source)
            for part in args  #207 (line in Coconut source)
            if (isinstance)(part.position, Just)],  #208 (line in Coconut source)
        key=_coconut.operator.itemgetter((0)))  #210 (line in Coconut source)

    @_coconut_tco  #213 (line in Coconut source)
    def _coconut_where_filled_0(i: int, parts: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, ArgOf])]) -> _coconut.typing.Sequence[ArgOf]:  #213 (line in Coconut source)

        while True:  #213 (line in Coconut source)
            _coconut_case_match_to_1 = parts  # (a position that nothing has is one of the others')  #214 (line in Coconut source)
            _coconut_match_iterators_0 = _coconut_match_iterators()  #216 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #216 (line in Coconut source)
            if TYPE_CHECKING:  #216 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #216 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #216 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #216 (line in Coconut source)
                _coconut_case_match_check_1 = True  #216 (line in Coconut source)
            if _coconut_case_match_check_1 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #216 (line in Coconut source)
                _coconut_match_iterators_0.clear()  #216 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #216 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #216 (line in Coconut source)
                return []  #216 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #217 (line in Coconut source)
                if TYPE_CHECKING:  #217 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #217 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #217 (line in Coconut source)
                    _coconut_match_set_name_position = _coconut.unmatched  #217 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut.unmatched  #217 (line in Coconut source)
                    position = _coconut.unmatched  #217 (line in Coconut source)
                    more = _coconut.unmatched  #217 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_1) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)):  #217 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_case_match_to_1), _coconut_case_match_to_1)) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_1) is not _coconut.list else _coconut_case_match_to_1  #217 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_1) >= 1:  #217 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #217 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #217 (line in Coconut source)
                            _coconut_match_set_name_position = _coconut_match_temp_2[0]  #217 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_1[1:]  #217 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_match_temp_3  #217 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #217 (line in Coconut source)
                if _coconut_case_match_check_1:  #217 (line in Coconut source)
                    position = _coconut_match_set_name_position  #217 (line in Coconut source)
                    more = _coconut_match_set_name_more  #217 (line in Coconut source)
                if _coconut_case_match_check_1 and not (position < i):  #217 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #217 (line in Coconut source)

                if _coconut_case_match_check_1 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #217 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #217 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #217 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(position, _), *more]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #217 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #217 (line in Coconut source)
                    if TYPE_CHECKING:  #217 (line in Coconut source)
                        assert position < i  #217 (line in Coconut source)
                    try:  #217 (line in Coconut source)
                        _coconut_tre_check_0 = _coconut_where_filled_0 is _coconut_recursive_func_0  #217 (line in Coconut source)
                    except _coconut.NameError:  #217 (line in Coconut source)
                        _coconut_tre_check_0 = False  #217 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #217 (line in Coconut source)
                        (i, parts,) = (i, more,)  #217 (line in Coconut source)
                        continue  #217 (line in Coconut source)
                    else:  #217 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_where_filled_0)(i, more)  #217 (line in Coconut source)

            if _coconut_case_match_check_1 is False:  #218 (line in Coconut source)
                if TYPE_CHECKING:  #218 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #218 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #218 (line in Coconut source)
                    _coconut_match_set_name_part = _coconut.unmatched  #218 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut.unmatched  #218 (line in Coconut source)
                    part = _coconut.unmatched  #218 (line in Coconut source)
                    more = _coconut.unmatched  #218 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_1) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)):  #218 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_case_match_to_1), _coconut_case_match_to_1)) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_1) is not _coconut.list else _coconut_case_match_to_1  #218 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_4) >= 1:  #218 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[0]  #218 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2) and (_coconut_match_temp_5[0] == i):  #218 (line in Coconut source)
                            _coconut_match_set_name_part = _coconut_match_temp_5[1]  #218 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_4[1:]  #218 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_match_temp_6  #218 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #218 (line in Coconut source)
                if _coconut_case_match_check_1:  #218 (line in Coconut source)
                    part = _coconut_match_set_name_part  #218 (line in Coconut source)
                    more = _coconut_match_set_name_more  #218 (line in Coconut source)
                if _coconut_case_match_check_1 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #218 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #218 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #218 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(==i, part), *more]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #218 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #218 (line in Coconut source)
                    return [part, *_coconut_where_filled_0(i + 1, more)]  #218 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                more = _coconut_sentinel  #219 (line in Coconut source)
            if _coconut_match_iterators_0 and not TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_match_iterators_0.clear()  #219 (line in Coconut source)
            return [*_coconut_where_others_1[:1], *_coconut_where_filled_0(i + 1, parts)]  #219 (line in Coconut source)
            return None  #213 (line in Coconut source)





    _coconut_recursive_func_0 = _coconut_where_filled_0  #213 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_filled_0, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "ArgOf": lambda: ArgOf})  #213 (line in Coconut source)


    return (_coconut_where_filled_0(0, _coconut_where_placed_0), Just(_coconut_where_others_1[0]) if _coconut_where_others_1 else nothing)  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #200 (line in Coconut source)


# groups
@_coconut_tco  #225 (line in Coconut source)
def _with_groups(prog: Prog) -> Prog:  #225 (line in Coconut source)
    """A program whose flags are in the group before them, or else a common one if every mode has them."""  #226 (line in Coconut source)
    _coconut_where_modes_0 = [mode._replace(flags=_continued(mode.flags)) for mode in prog.modes]  #238 (line in Coconut source)
    def _coconut_lambda_0(flag: _Flag):  #239 (line in Coconut source)
        return (tuple(flag.flagNames), flag.flagInfo, flag.flagType, flag.flagHelp)  #240 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_Flag": lambda: _Flag})  #239 (line in Coconut source)



    _coconut_where_same_0 = _coconut_lambda_0  #239 (line in Coconut source)
    _coconut_where_shown_0 = [  #242 (line in Coconut source)
        _coconut_where_same_0(part.flag)  #243 (line in Coconut source)
        for mode in  #244 (line in Coconut source)
        _coconut_where_modes_0 for part in mode.flags  #245 (line in Coconut source)
        if (isinstance)(part, FlagOf) and part.group == nothing]  #246 (line in Coconut source)
    _coconut_where_common_2 = [flag for flag in _coconut_where_shown_0 if _coconut_where_shown_0.count(flag) == len(_coconut_where_modes_0)]  #248 (line in Coconut source)


    return _coconut_tail_call_of(prog._replace)(modes=[  #227 (line in Coconut source)
        mode._replace(flags=[  #228 (line in Coconut source)
            part._replace(group=Just(_COMMON))  #229 (line in Coconut source)
            if (isinstance)(part, FlagOf) and part.group == nothing and _coconut_where_same_0(  #230 (line in Coconut source)
                part.flag  #231 (line in Coconut source)
            ) in  #232 (line in Coconut source)
            _coconut_where_common_2 else part  #233 (line in Coconut source)
            for part in mode.flags])  #234 (line in Coconut source)
        for mode in _coconut_where_modes_0])  #236 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_groups)  #225 (line in Coconut source)


def _continued(parts: _coconut.typing.Sequence[(_coconut.typing.Union[FlagOf, ArgOf])]) -> _coconut.typing.Sequence[(_coconut.typing.Union[FlagOf, ArgOf])]:  #251 (line in Coconut source)
    def _coconut_where_next__0(so_far: T.Any, part: _coconut.typing.Union[FlagOf, ArgOf]) -> T.Any:  #253 (line in Coconut source)
        group, _ = so_far  #254 (line in Coconut source)
        if (isinstance)(part, ArgOf):  #255 (line in Coconut source)
            return (group, part)  #256 (line in Coconut source)
        mine = part.group or group  #257 (line in Coconut source)
        return (mine, part._replace(group=mine))  #258 (line in Coconut source)


    # flags that programs have by themselves


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_next__0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "FlagOf": lambda: FlagOf, "ArgOf": lambda: ArgOf})  #253 (line in Coconut source)


    return [part for _, part in scan(_coconut_where_next__0, parts, (nothing, None))][1:]  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continued)  #251 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _with_builtins(prog: Prog) -> Prog:  #264 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def _coconut_where_version_0(text: _coconut.typing.Sequence[str], found: CmdArgs[T.Any]) -> CmdArgs[T.Any]:  #268 (line in Coconut source)
        return _coconut_tail_call_of(found._replace)(cmdArgsVersion=Just(unlines(text)))  #269 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_version_0, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "CmdArgs": lambda: CmdArgs, "T": lambda: T})  #268 (line in Coconut source)


    @_coconut_tco  #271 (line in Coconut source)
    def _coconut_where_verbose_0(level: Verbosity, found: CmdArgs[T.Any]) -> CmdArgs[T.Any]:  #271 (line in Coconut source)
        return _coconut_tail_call_of(found._replace)(cmdArgsVerbosity=Just(level))  #272 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_verbose_0, None, lambda: {"Verbosity": lambda: Verbosity, "CmdArgs": lambda: CmdArgs, "T": lambda: T})  #271 (line in Coconut source)


    @_coconut_tco  #274 (line in Coconut source)
    def _coconut_where_wrapped_0(flag: _Flag) -> FlagOf:  #274 (line in Coconut source)
        return _coconut_tail_call_of(FlagOf)("", flag, True, Just(_COMMON) if len(prog.modes) > 1 else nothing)  #275 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_wrapped_0, None, lambda: {"_Flag": lambda: _Flag, "FlagOf": lambda: FlagOf})  #274 (line in Coconut source)


    _coconut_where_loud_0, _coconut_where_quiet_0 = flagsVerbosity(_coconut_where_verbose_0)  #277 (line in Coconut source)
    _coconut_where_loud_arg_0, _coconut_where_quiet_arg_0 = prog.verbosityArgs  #278 (line in Coconut source)
    # (_with_help says what this one does)
    _coconut_where_help_flag_0: _Flag = flagHelpFormat(lambda _shape, _text, found: found)  #280 (line in Coconut source)
    _coconut_where_extra_0 = [  #281 (line in Coconut source)
        *_changed_part(prog.helpArg, _coconut_where_wrapped_0(_coconut_where_help_flag_0)),  #282 (line in Coconut source)
        *_changed_part(  #283 (line in Coconut source)
            prog.versionArg,  #284 (line in Coconut source)
            _coconut_where_wrapped_0(flagVersion(_coconut_partial(_coconut_where_version_0, prog.output(prog.versionArg))))),  #285 (line in Coconut source)
            *(_coconut_where_wrapped_0(flagNumericVersion(_coconut_partial(_coconut_where_version_0, number)))  #288 (line in Coconut source)
            for number in catMaybes([prog.numericVersion(),])),  #289 (line in Coconut source)
        *_changed_part(_coconut_where_loud_arg_0, _coconut_where_wrapped_0(_coconut_where_loud_0)),  #291 (line in Coconut source)
        *_changed_part(_coconut_where_quiet_arg_0, _coconut_where_wrapped_0(_coconut_where_quiet_0))]  #292 (line in Coconut source)


    return _coconut_tail_call_of(prog._replace)(modes=[  #265 (line in Coconut source)
        mode._replace(flags=[*mode.flags, *_coconut_where_extra_0]) for mode in prog.modes])  #266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_builtins)  #264 (line in Coconut source)


def _changed(arg: Maybe[Builtin], flag: _Flag) -> _coconut.typing.Sequence[_Flag]:  #296 (line in Coconut source)
    _coconut_case_match_to_2 = arg  #297 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #298 (line in Coconut source)
    if TYPE_CHECKING:  #298 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #298 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #298 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #298 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #298 (line in Coconut source)
            _coconut_case_match_check_2 = True  #298 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #298 (line in Coconut source)
        return []  #298 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #299 (line in Coconut source)
            _coconut_match_set_name_builtin = _coconut.unmatched  #299 (line in Coconut source)
            builtin = _coconut.unmatched  #299 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #299 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #299 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #299 (line in Coconut source)
                _coconut_match_set_name_builtin = _coconut_match_temp_8[0]  #299 (line in Coconut source)
                _coconut_case_match_check_2 = True  #299 (line in Coconut source)
        if _coconut_case_match_check_2:  #299 (line in Coconut source)
            builtin = _coconut_match_set_name_builtin  #299 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #299 (line in Coconut source)
            return [flag._replace(  #299 (line in Coconut source)
                flagNames=[*builtin.names, *([] if builtin.explicit else flag.flagNames)],  #300 (line in Coconut source)
                flagHelp=fromMaybe(flag.flagHelp, builtin.about)),]  #301 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #297 (line in Coconut source)
        if TYPE_CHECKING:  #297 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #297 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #297 (line in Coconut source)
                _coconut.match_already_handled()  #297 (line in Coconut source)
            else:  #297 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #297 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #297 (line in Coconut source)

    raise _coconut_MatchError('match arg:', _coconut_case_match_to_2)  #297 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #296 (line in Coconut source)


def _changed_part(arg: Maybe[Builtin], part: FlagOf) -> _coconut.typing.Sequence[FlagOf]:  #305 (line in Coconut source)
    return [  #306 (line in Coconut source)
        part._replace(flag=flag, group=arg.__bind__(((lambda _coconut_obj: _coconut_obj.group) if TYPE_CHECKING else _coconut.operator.attrgetter("group"))) or part.group)  #307 (line in Coconut source)
        for flag in _changed(arg, part.flag)]  #308 (line in Coconut source)


# --help


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_part)  #305 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def _with_help(prog: Prog, mode: _Mode, before: str="") -> _Mode:  #315 (line in Coconut source)
    """A mode whose --help shows it, as do those of the modes in it."""  #316 (line in Coconut source)
    _coconut_where_inner_0 = mode._replace(modeGroupModes=mode.modeGroupModes.__fmap__(  #322 (line in Coconut source)
        _coconut_complex_partial(_with_help, {0: prog, 2: f"{before}{mode.modeNames[0]} "}, 3, ())))  #323 (line in Coconut source)

    @_coconut_tco  #326 (line in Coconut source)
    def _coconut_where_shown_1(shape: HelpFormat,  #327 (line in Coconut source)
        text: TextFormat,  #328 (line in Coconut source)
        found: CmdArgs[T.Any]  #329 (line in Coconut source)
        ) -> CmdArgs[T.Any]:  #330 (line in Coconut source)
        return _coconut_tail_call_of(found._replace)(cmdArgsHelp=Just(showText(text, helpText(  #331 (line in Coconut source)
            prog.output(prog.helpArg),  #332 (line in Coconut source)
            shape,  #333 (line in Coconut source)
            _hiding_common(_coconut_where_inner_0)._replace(  #334 (line in Coconut source)
                modeNames=[before + name for name in mode.modeNames])))))  #335 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_shown_1, None,  #326 (line in Coconut source)
        lambda: {"HelpFormat": lambda: HelpFormat,  #327 (line in Coconut source)
        "TextFormat": lambda: TextFormat, "CmdArgs": lambda: CmdArgs, "T": lambda: T})  #328 (line in Coconut source)


    _coconut_where_help_flags_0 = _changed(prog.helpArg, flagHelpFormat(_coconut_where_shown_1))  #339 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_inner_0._replace)(modeGroupFlags=_coconut_where_inner_0.modeGroupFlags.__fmap__(  #317 (line in Coconut source)
        lambda flag: _coconut_where_help_flags_0[0] if _coconut_where_help_flags_0 and _coconut_where_help_flags_0[  #318 (line in Coconut source)
            0  #319 (line in Coconut source)
        ].flagNames == flag.flagNames else flag))  #320 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_help)  #315 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def _hiding_common(mode: _Mode) -> _Mode:  #342 (line in Coconut source)
    """A mode whose own modes don't show the flags that all of them have."""  #343 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    def _coconut_where_hidden_0(inner: _Mode) -> _Mode:  #345 (line in Coconut source)
        common, others = _split_common(inner.modeGroupFlags)  #346 (line in Coconut source)
        return _coconut_tail_call_of(_hiding_common(inner)._replace)(modeGroupFlags=others._replace(  #347 (line in Coconut source)
            groupHidden=[*others.groupHidden, *common]))  #348 (line in Coconut source)


    # a value's arguments


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_hidden_0, None, lambda: {"_Mode": lambda: _Mode})  #345 (line in Coconut source)


    return _coconut_tail_call_of(mode._replace)(modeGroupModes=mode.modeGroupModes.__fmap__(_coconut_where_hidden_0))  #344 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hiding_common)  #342 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def _with_reform(prog: Prog, mode: _Mode) -> _Mode:  #355 (line in Coconut source)
    return _coconut_tail_call_of(mode._replace)(  #356 (line in Coconut source)
        modeReform=_coconut_partial(_reform, prog),  #357 (line in Coconut source)
        modeGroupModes=mode.modeGroupModes.__fmap__(_coconut_partial(_with_reform, prog)))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_reform)  #355 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def _reform(prog: Prog, found: CmdArgs[T.Any]) -> Maybe[_coconut.typing.Sequence[str]]:  #362 (line in Coconut source)
    """The built-in flags that a command line had."""  #363 (line in Coconut source)
    _coconut_where_loud_1, _coconut_where_quiet_1 = prog.verbosityArgs  #370 (line in Coconut source)

    def _coconut_where_named_0(name: str, arg: Maybe[Builtin], on: bool) -> _coconut.typing.Sequence[str]:  #372 (line in Coconut source)
        names = [n for builtin in catMaybes([arg,]) for n in (*builtin.names, name)]  #373 (line in Coconut source)
        long = [f"--{n}" for n in names if len(n) != 1]  #374 (line in Coconut source)
        return (long or [f"-{n}" for n in names])[:1] if on else []  #375 (line in Coconut source)


    # names


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_named_0, None, lambda: {"str": lambda: str, "Maybe": lambda: Maybe, "Builtin": lambda: Builtin, "bool": lambda: bool, "_coconut": lambda: _coconut})  #372 (line in Coconut source)


    return _coconut_tail_call_of(Just)(  #364 (line in Coconut source)
        [*_coconut_where_named_0("help", prog.helpArg, isJust(found.cmdArgsHelp)),  #365 (line in Coconut source)
        *_coconut_where_named_0("version", prog.versionArg, isJust(found.cmdArgsVersion)),  #366 (line in Coconut source)
        *_coconut_where_named_0("verbose", _coconut_where_loud_1, found.cmdArgsVerbosity == Just(Loud())),  #367 (line in Coconut source)
        *_coconut_where_named_0("quiet", _coconut_where_quiet_1, found.cmdArgsVerbosity == Just(Quiet()))])  #368 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reform)  #362 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def _with_names(prog: Prog) -> Prog:  #381 (line in Coconut source)
    return _coconut_tail_call_of(prog._replace)(modes=[  #382 (line in Coconut source)
        mode._replace(  #383 (line in Coconut source)
            mode=mode.mode._replace(modeNames=[  #384 (line in Coconut source)
                *([f"[{these[0]}]",] if mode.isDefault else []), *these]),  #385 (line in Coconut source)
            flags=_named_flags(mode.flags))  #387 (line in Coconut source)
        for mode, these in zip(prog.modes, _names([(  #389 (line in Coconut source)
                mode.mode.modeNames,  #391 (line in Coconut source)
                [] if mode.explicit else [  #392 (line in Coconut source)
                    _as_name(type(mode.mode.modeValue.cmdArgsValue).__name__),])  #393 (line in Coconut source)
            for mode in prog.modes]))])  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_names)  #381 (line in Coconut source)


def _named_flags(parts: _coconut.typing.Sequence[(_coconut.typing.Union[FlagOf, ArgOf])]) -> _coconut.typing.Sequence[(_coconut.typing.Union[FlagOf, ArgOf])]:  #401 (line in Coconut source)
    """Flags with the names of their fields, and the first letters of those."""  #402 (line in Coconut source)
    _coconut_where_long_0 = _name_flags(  #404 (line in Coconut source)
        lambda part: [] if part.explicit else [  #405 (line in Coconut source)
            _as_name(fromMaybe(part.field, part.choice)),],  #406 (line in Coconut source)
        [part for part in parts if (isinstance)(part, FlagOf)])  #408 (line in Coconut source)
    _coconut_where_short_0 = _name_flags(  #410 (line in Coconut source)
        lambda part: ([]  #411 (line in Coconut source)
            if part.explicit or any((len(name) == 1 for name in part.flag.flagNames))  #413 (line in Coconut source)
            else [*nub([name[:1] for name in part.flag.flagNames]),]), _coconut_where_long_0)  #414 (line in Coconut source)


    return [*(part for part in parts if (isinstance)(part, ArgOf)), *_coconut_where_short_0]  #403 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named_flags)  #401 (line in Coconut source)


def _name_flags(wanted: _coconut.typing.Callable[[FlagOf], _coconut.typing.Sequence[str]], parts: _coconut.typing.Sequence[FlagOf]) -> _coconut.typing.Sequence[FlagOf]:  #420 (line in Coconut source)
    return [  #421 (line in Coconut source)
        part._replace(flag=part.flag._replace(flagNames=these))  #422 (line in Coconut source)
        for part, these in zip(  #423 (line in Coconut source)
            parts, _names([(part.flag.flagNames, wanted(part)) for part in parts]))]  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_flags)  #420 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def _as_name(name: str) -> str:  #429 (line in Coconut source)
    return _coconut_tail_call_of(name.removesuffix("_").lower().replace)("_", "-")  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_name)  #429 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def _names(xs: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[str]])]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[str]]:  #432 (line in Coconut source)
    """
    What each thing is called, given what it has to be, and what it would be if
    nothing else was.
    """  #436 (line in Coconut source)
    have = [name for names, _ in xs for name in names]  #437 (line in Coconut source)
    if len({*have}) < len(have):  #438 (line in Coconut source)
        return _coconut_tail_call_of(err)(  #439 (line in Coconut source)
            "repeated names", " ".join(nub([n for n in have if have.count(n) > 1])))  #440 (line in Coconut source)
    want = [name for _, names in xs for name in names]  #442 (line in Coconut source)
    found = [  #443 (line in Coconut source)
        [*mine, *(name for name in wanted if name not in have and want.count(name) == 1)]  #444 (line in Coconut source)
        for mine, wanted in xs]  #445 (line in Coconut source)
    if all(found):  #447 (line in Coconut source)
        return found  #447 (line in Coconut source)
    return _coconut_tail_call_of(err)("no available name", "?")  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #432 (line in Coconut source)


__all__ = [  #450 (line in Coconut source)
    "global_",]  #451 (line in Coconut source)

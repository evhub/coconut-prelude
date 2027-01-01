#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x628008c1

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/System/Console/CmdArgs/Explicit/Process.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Explicit.Process (from the cmdargs package): goes
through a command line's arguments.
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
from prelude.base.types import either  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Arg  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Flag  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagNone  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagOptRare  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagReq  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Mode  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import fromFlagOpt  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeFlags  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeModes  #10 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)

@_coconut_tco  #27 (line in Coconut source)
def process(mode: Mode[_coconut_typevar_A_0], args: _coconut.typing.Sequence[str]) -> Either[str, _coconut_typevar_A_0]:  #23 (line in Coconut source)
    """
    process :: Mode a -> [String] -> Either String a
    -- a command line's value, or what's wrong with it
    """  #27 (line in Coconut source)
    while True:  #23 (line in Coconut source)
        modes = modeModes(mode)  #28 (line in Coconut source)
        found = (  #29 (line in Coconut source)
            lookupName([(m.modeNames, m) for m in modes], args[0]) if args else NotFound())  #30 (line in Coconut source)
        _coconut_case_match_to_0 = found  #32 (line in Coconut source)
        if not TYPE_CHECKING:  #33 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #33 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
        if TYPE_CHECKING:  #33 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #33 (line in Coconut source)
            _coconut_match_set_name_names = _coconut.unmatched  #33 (line in Coconut source)
            names = _coconut.unmatched  #33 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ambiguous):  #33 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Ambiguous, 'Ambiguous', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #33 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_1[0]  #33 (line in Coconut source)
                _coconut_case_match_check_0 = True  #33 (line in Coconut source)
        if _coconut_case_match_check_0:  #33 (line in Coconut source)
            names = _coconut_match_set_name_names  #33 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #33 (line in Coconut source)
            return _coconut_tail_call_of(Left)(_ambiguous("mode", args[0], names))  #33 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #34 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #34 (line in Coconut source)
                inner = _coconut.unmatched  #34 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Found):  #34 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Found, 'Found', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #34 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_2[0]  #34 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_case_match_check_0:  #34 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #34 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #34 (line in Coconut source)
                try:  #34 (line in Coconut source)
                    _coconut_tre_check_0 = process is _coconut_recursive_func_0  #34 (line in Coconut source)
                except _coconut.NameError:  #34 (line in Coconut source)
                    _coconut_tre_check_0 = False  #34 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #34 (line in Coconut source)
                    (mode, args,) = (inner, args[1:],)  #34 (line in Coconut source)
                    continue  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    return _coconut_tail_call_of(process)(inner, args[1:])  #34 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #35 (line in Coconut source)
            if TYPE_CHECKING:  #35 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #35 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, NotFound):  #35 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, NotFound, 'NotFound', 0)  # type: _coconut_matched_fields  #35 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #35 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_case_match_check_0 and not ((  #35 (line in Coconut source)
                mode.modeArgs == ([], nothing)  #36 (line in Coconut source)
                and args  #37 (line in Coconut source)
                and modes  #38 (line in Coconut source)
                and not "".join(args).startswith("-"))):  #39 (line in Coconut source)
                _coconut_case_match_check_0 = False  #35 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #35 (line in Coconut source)
                if TYPE_CHECKING:  #35 (line in Coconut source)
                    assert (mode.modeArgs == ([], nothing)  #36 (line in Coconut source)
                        and args  #37 (line in Coconut source)
                        and modes  #38 (line in Coconut source)
                        and not "".join(args).startswith("-"))  #39 (line in Coconut source)
                return _coconut_tail_call_of(Left)(  #41 (line in Coconut source)
                    f"Missing mode, wanted any of: {' '.join([n for m in modes for n in m.modeNames])}")  #42 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #44 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_case_match_to_0 or _coconut.isinstance(_coconut_case_match_to_0, NotFound)):  #44 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, NotFound, 'NotFound', 0) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #44 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #44 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #44 (line in Coconut source)
                return _coconut_tail_call_of(either)(  #45 (line in Coconut source)
                    Left, mode.modeCheck, _go(mode, _Going(mode.modeValue, args, 0, nothing)))  #46 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #32 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Ambiguous, 1)[0] or Ambiguous) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Found, 1)[0] or Found) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(NotFound, 0)[0] or NotFound):  #32 (line in Coconut source)
                    _coconut.match_already_handled()  #32 (line in Coconut source)
                else:  #32 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #32 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #32 (line in Coconut source)

        raise _coconut_MatchError('match found:', _coconut_case_match_to_0)  #32 (line in Coconut source)
        return None  #23 (line in Coconut source)

_coconut_recursive_func_0 = process  #23 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(process)  #23 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields__Going(_coconut.typing.Tuple['_coconut_typevar_A_1', '_coconut.typing.Sequence[str]', 'int', 'Maybe[str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #50 (line in Coconut source)
        __match_args__ = ('val', 'args', 'argsCount', 'err')  #50 (line in Coconut source)
        def __new__(cls, val: '_coconut_typevar_A_1', args: '_coconut.typing.Sequence[str]', argsCount: 'int', err: 'Maybe[str]'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def val(self) -> '_coconut_typevar_A_1':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def args(self) -> '_coconut.typing.Sequence[str]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def argsCount(self) -> 'int':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def err(self) -> 'Maybe[str]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields__Going(_coconut.NamedTuple("_Going", [("val", '_coconut_typevar_A_1'), ("args", '_coconut.typing.Sequence[str]'), ("argsCount", 'int'), ("err", 'Maybe[str]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class _Going(_coconut_data_fields__Going[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #50 (line in Coconut source)
    """A command line that's being gone through: how many arguments without names there were, and an error."""  #51 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('val', 'args', 'argsCount', 'err')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        val: _coconut_typevar_A_1  #50 (line in Coconut source)
        args: _coconut.typing.Sequence[str]  #50 (line in Coconut source)
        argsCount: int  #50 (line in Coconut source)
        err: Maybe[str]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val, args, argsCount, err,) = _coconut.data_field_getters(4)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('val', 'args', 'argsCount', 'err'))  #50 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def _wrong(state: _Going[T.Any], message: str) -> _Going[T.Any]:  #54 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(err=Just(message))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrong)  #54 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def _updated(state: _Going[T.Any], result: Either[str, T.Any]) -> _Going[T.Any]:  #58 (line in Coconut source)
    return _coconut_tail_call_of(either)(_coconut_partial(_wrong, state), lambda x: state._replace(val=x), result)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #58 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def _go(mode: Mode[_coconut_typevar_A_2], state: _Going[_coconut_typevar_A_2]) -> Either[str, _coconut_typevar_A_2]:  #62 (line in Coconut source)
    while True:  #62 (line in Coconut source)
        _coconut_case_match_to_1 = state.err  #63 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #64 (line in Coconut source)
            _coconut_match_set_name_message = _coconut.unmatched  #64 (line in Coconut source)
            message = _coconut.unmatched  #64 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #64 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #64 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_4[0]  #64 (line in Coconut source)
                _coconut_case_match_check_1 = True  #64 (line in Coconut source)
        if _coconut_case_match_check_1:  #64 (line in Coconut source)
            message = _coconut_match_set_name_message  #64 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #64 (line in Coconut source)
            return _coconut_tail_call_of(Left)(message)  #65 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #66 (line in Coconut source)
                assert not _coconut.isinstance(state.err, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #66 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #66 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #66 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    assert _coconut.isinstance(state.err, Nothing)  #66 (line in Coconut source)
                pass  #67 (line in Coconut source)
            else:  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #63 (line in Coconut source)
                        _coconut.match_already_handled()  #63 (line in Coconut source)
                    else:  #63 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #63 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #63 (line in Coconut source)
                    assert not _coconut.isinstance(state.err, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #63 (line in Coconut source)

        if state.args:  #68 (line in Coconut source)
            try:  #69 (line in Coconut source)
                _coconut_tre_check_0 = _go is _coconut_recursive_func_1  #69 (line in Coconut source)
            except _coconut.NameError:  #69 (line in Coconut source)
                _coconut_tre_check_0 = False  #69 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #69 (line in Coconut source)
                (mode, state,) = (mode, _next(mode, state.args[0], state._replace(args=state.args[1:])),)  #69 (line in Coconut source)
                continue  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                return _coconut_tail_call_of(_go)(mode, _next(mode, state.args[0], state._replace(args=state.args[1:])))  #69 (line in Coconut source)

        least, most = _args_range(mode)  #70 (line in Coconut source)
        if state.argsCount >= least:  #71 (line in Coconut source)
            return _coconut_tail_call_of(Right)(state.val)  #71 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #71 (line in Coconut source)
            f"Expected {('exactly' if most == Just(least) else 'at least')} {least} "  #72 (line in Coconut source)
            + f"unnamed arguments, but got only {state.argsCount}")  #73 (line in Coconut source)
        return None  #62 (line in Coconut source)


_coconut_recursive_func_1 = _go  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go)  #62 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def _next(mode: Mode[T.Any], arg: str, state: _Going[T.Any]) -> _Going[T.Any]:  #77 (line in Coconut source)

        if arg == "--":  #79 (line in Coconut source)
            return _rest(mode, state)  #79 (line in Coconut source)
        _coconut_case_item_0 = arg  #80 (line in Coconut source)
        if _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_text_0 = _coconut_sentinel  #80 (line in Coconut source)
            _coconut_where_name_0 = _coconut_case_text_0.partition("=")[0]  #83 (line in Coconut source)
            return _long(  #80 (line in Coconut source)
                _flag_named(mode, _coconut_where_name_0, True), _coconut_where_name_0, _coconut_case_text_0, state)  #81 (line in Coconut source)

        _coconut_case_item_1 = arg  #84 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            _coconut_case_text_1 = _coconut_sentinel  #84 (line in Coconut source)
            if _coconut_case_text_1:  #84 (line in Coconut source)
                return _short(_flag_named(mode, _coconut_case_text_1[0], False), _coconut_case_text_1[0], _coconut_case_text_1[1:], state)  #85 (line in Coconut source)
        return _unnamed(mode, arg, state)  #86 (line in Coconut source)


else:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    @_coconut_match_params('0 mode, arg, state', {"mode": 'Mode[T.Any]', "arg": 'str', "state": '_Going[T.Any]', "return": '_Going[T.Any]'})  #77 (line in Coconut source)
    def _next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #77 (line in Coconut source)
        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("mode" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                if _coconut_match_args[1] == "--":  #79 (line in Coconut source)
                    _coconut_match_set_name_mode = _coconut_match_args[0]  #79 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #79 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_6  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #79 (line in Coconut source)
                state = _coconut_match_set_name_state  #79 (line in Coconut source)

                return _coconut_tail_call_of(_rest)(mode, state)  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("mode" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("--")):  #80 (line in Coconut source)
                    _coconut_match_set_name_mode = _coconut_match_args[0]  #80 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #80 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1][2:]  #80 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_7  #80 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_8  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #80 (line in Coconut source)
                text = _coconut_match_set_name_text  #80 (line in Coconut source)
                state = _coconut_match_set_name_state  #80 (line in Coconut source)

                _coconut_where_name_0 = text.partition("=")[0]  #83 (line in Coconut source)
                return _coconut_tail_call_of(_long)(  #80 (line in Coconut source)
                    _flag_named(mode, _coconut_where_name_0, True), _coconut_where_name_0, text, state)  #81 (line in Coconut source)


        if not _coconut_match_check_0:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("mode" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("-")):  #84 (line in Coconut source)
                    _coconut_match_set_name_mode = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #84 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1][1:]  #84 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_9  #84 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_10  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #84 (line in Coconut source)
                text = _coconut_match_set_name_text  #84 (line in Coconut source)
                state = _coconut_match_set_name_state  #84 (line in Coconut source)
                if text:  #84 (line in Coconut source)

                    return _coconut_tail_call_of(_short)(_flag_named(mode, text[0], False), text[0], text[1:], state)  #85 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut_match_check_0 = False  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("mode" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arg" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("mode")  #86 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arg")  #86 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #86 (line in Coconut source)
                _coconut_match_set_name_mode = _coconut_match_temp_11  #86 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_12  #86 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_13  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #86 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #86 (line in Coconut source)
                state = _coconut_match_set_name_state  #86 (line in Coconut source)

                return _coconut_tail_call_of(_unnamed)(mode, arg, state)  #86 (line in Coconut source)



        if _coconut_match_check_0 is False:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)




@_coconut_tco  #89 (line in Coconut source)
def _rest(mode: Mode[T.Any], state: _Going[T.Any]) -> _Going[T.Any]:  #89 (line in Coconut source)
    """The arguments after a --."""  #90 (line in Coconut source)
    while True:  #89 (line in Coconut source)
        if state.args and state.err == nothing:  #93 (line in Coconut source)
            try:  #92 (line in Coconut source)
                _coconut_tre_check_0 = _rest is _coconut_recursive_func_2  #92 (line in Coconut source)
            except _coconut.NameError:  #92 (line in Coconut source)
                _coconut_tre_check_0 = False  #92 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #92 (line in Coconut source)
                (mode, state,) = (mode, _unnamed(mode, state.args[0], state._replace(args=state.args[1:])),)  #92 (line in Coconut source)
                continue  #92 (line in Coconut source)
            else:  #92 (line in Coconut source)
                return _coconut_tail_call_of(_rest)(mode, _unnamed(mode, state.args[0], state._replace(args=state.args[1:])))  #92 (line in Coconut source)
        return state  #93 (line in Coconut source)
        return None  #89 (line in Coconut source)


_coconut_recursive_func_2 = _rest  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #89 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _flag_named(mode: Mode[T.Any], name: str, long: bool) -> _coconut.typing.Union[Flag[T.Any], str]:  #98 (line in Coconut source)
    """The flag with a name, or else what's wrong."""  #99 (line in Coconut source)
    found = lookupName([  #100 (line in Coconut source)
            ([n for n in flag.flagNames if (len(n) > 1) == long], flag)  #102 (line in Coconut source)
            for flag in modeFlags(mode)],  #103 (line in Coconut source)
        name)  #105 (line in Coconut source)
    _coconut_where_dashes_0 = "--" if long else "-"  #112 (line in Coconut source)


    _coconut_case_match_to_2 = found  #107 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #108 (line in Coconut source)
    if TYPE_CHECKING:  #108 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #108 (line in Coconut source)
        _coconut_match_set_name_names = _coconut.unmatched  #108 (line in Coconut source)
        names = _coconut.unmatched  #108 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Ambiguous):  #108 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, Ambiguous, 'Ambiguous', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #108 (line in Coconut source)
            _coconut_match_set_name_names = _coconut_match_temp_14[0]  #108 (line in Coconut source)
            _coconut_case_match_check_2 = True  #108 (line in Coconut source)
    if _coconut_case_match_check_2:  #108 (line in Coconut source)
        names = _coconut_match_set_name_names  #108 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #108 (line in Coconut source)
        return _coconut_tail_call_of(_ambiguous)("flag", _coconut_where_dashes_0 + name, names)  #108 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #109 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, NotFound):  #109 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, NotFound, 'NotFound', 0)  # type: _coconut_matched_fields  #109 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #109 (line in Coconut source)
                _coconut_case_match_check_2 = True  #109 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #109 (line in Coconut source)
            return f"Unknown flag: {_coconut_where_dashes_0}{name}"  #109 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #110 (line in Coconut source)
            _coconut_match_set_name_flag = _coconut.unmatched  #110 (line in Coconut source)
            flag = _coconut.unmatched  #110 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Found):  #110 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, Found, 'Found', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #110 (line in Coconut source)
                _coconut_match_set_name_flag = _coconut_match_temp_16[0]  #110 (line in Coconut source)
                _coconut_case_match_check_2 = True  #110 (line in Coconut source)
        if _coconut_case_match_check_2:  #110 (line in Coconut source)
            flag = _coconut_match_set_name_flag  #110 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #110 (line in Coconut source)
            return flag  #110 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #107 (line in Coconut source)
        if TYPE_CHECKING:  #107 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #107 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Ambiguous, 1)[0] or Ambiguous) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(NotFound, 0)[0] or NotFound) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Found, 1)[0] or Found):  #107 (line in Coconut source)
                _coconut.match_already_handled()  #107 (line in Coconut source)
            else:  #107 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #107 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #107 (line in Coconut source)

    raise _coconut_MatchError('match found:', _coconut_case_match_to_2)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flag_named)  #98 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def _long(flag: _coconut.typing.Union[Flag[T.Any], str], name: str, text: str, state: _Going[T.Any]) -> _Going[T.Any]:  #115 (line in Coconut source)

        if _coconut.isinstance(flag, str):  #122 (line in Coconut source)
            message = flag  #122 (line in Coconut source)
            return _wrong(state, message)  #122 (line in Coconut source)
        if "=" in text:  #123 (line in Coconut source)
            if flag.flagInfo == FlagNone():  #124 (line in Coconut source)
                return _wrong(state, f"Unhandled argument to flag, none expected: --{text}")  #125 (line in Coconut source)
            return _updated(state, flag.flagValue(text.partition("=")[2], state.val))  #126 (line in Coconut source)
        return _without_value(flag, f"--{text}", state)  #127 (line in Coconut source)


else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('2 flag, name, text, state', {"flag": '_coconut.typing.Union[Flag[T.Any], str]', "name": 'str', "text": 'str', "state": '_Going[T.Any]', "return": '_Going[T.Any]'})  #115 (line in Coconut source)
    def _long(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("message" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], str):  #122 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_args[0]  #122 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #122 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_17  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                message = _coconut_match_set_name_message  #122 (line in Coconut source)
                state = _coconut_match_set_name_state  #122 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)(state, message)  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("flag" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_set_name_flag = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #123 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #123 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_18  #123 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_19  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                flag = _coconut_match_set_name_flag  #123 (line in Coconut source)
                text = _coconut_match_set_name_text  #123 (line in Coconut source)
                state = _coconut_match_set_name_state  #123 (line in Coconut source)
                if "=" in text:  #123 (line in Coconut source)

                    if flag.flagInfo == FlagNone():  #124 (line in Coconut source)
                        return _coconut_tail_call_of(_wrong)(state, f"Unhandled argument to flag, none expected: --{text}")  #125 (line in Coconut source)
                    return _coconut_tail_call_of(_updated)(state, flag.flagValue(text.partition("=")[2], state.val))  #126 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_1 = False  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("flag" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_set_name_flag = _coconut_match_args[0]  #127 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #127 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #127 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_20  #127 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_21  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_1 = True  #127 (line in Coconut source)
            if _coconut_match_check_1:  #127 (line in Coconut source)
                flag = _coconut_match_set_name_flag  #127 (line in Coconut source)
                text = _coconut_match_set_name_text  #127 (line in Coconut source)
                state = _coconut_match_set_name_state  #127 (line in Coconut source)

                return _coconut_tail_call_of(_without_value)(flag, f"--{text}", state)  #127 (line in Coconut source)



        if _coconut_match_check_1 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _long', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




@_coconut_tco  #130 (line in Coconut source)
def _without_value(  #130 (line in Coconut source)
    flag: Flag[T.Any],  #131 (line in Coconut source)
    shown: str,  #132 (line in Coconut source)
    state: _Going[T.Any]  #133 (line in Coconut source)
    ) -> _Going[T.Any]:  #134 (line in Coconut source)
    """A flag with no value after an =, which can be the next argument."""  #135 (line in Coconut source)
    _coconut_case_match_to_3 = flag.flagInfo  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_sentinel  #137 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #137 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, FlagNone if TYPE_CHECKING or _coconut_type(FlagNone) is _coconut_type else _coconut_checkable(FlagNone)):  #137 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_3, FlagNone, 'FlagNone', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #137 (line in Coconut source)
            _coconut_case_match_check_3 = True  #137 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #137 (line in Coconut source)
        return _coconut_tail_call_of(_updated)(state, flag.flagValue("", state.val))  #137 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #138 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, FlagReq if TYPE_CHECKING or _coconut_type(FlagReq) is _coconut_type else _coconut_checkable(FlagReq)):  #138 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_3, FlagReq, 'FlagReq', 0)  # type: _coconut_matched_fields  #138 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #138 (line in Coconut source)
                _coconut_case_match_check_3 = True  #138 (line in Coconut source)
        if _coconut_case_match_check_3 and not (not state.args):  #138 (line in Coconut source)
            _coconut_case_match_check_3 = False  #138 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                assert not state.args  #138 (line in Coconut source)
            return _coconut_tail_call_of(_wrong)(  #138 (line in Coconut source)
                state, f"Flag requires argument: {shown}")  #139 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #141 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_22 is _coconut_case_match_to_3 or _coconut.isinstance(_coconut_case_match_to_3, FlagReq if TYPE_CHECKING or _coconut_type(FlagReq) is _coconut_type else _coconut_checkable(FlagReq))):  #141 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_3, FlagReq, 'FlagReq', 0) if TYPE_CHECKING or _coconut_match_temp_22 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #141 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #141 (line in Coconut source)
                _coconut_case_match_check_3 = True  #141 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #141 (line in Coconut source)
            return _coconut_tail_call_of(_updated)(  #142 (line in Coconut source)
                state._replace(args=state.args[1:]),  #143 (line in Coconut source)
                flag.flagValue(state.args[0], state.val))  #144 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        info = _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #146 (line in Coconut source)
        assert not _coconut.isinstance(_coconut_case_match_to_3, (_coconut.unhandled_data_type(FlagNone, 0)[0] or FlagNone, _coconut.unhandled_data_type(FlagReq, 0)[0] or FlagReq))  #146 (line in Coconut source)
    info = _coconut_case_match_to_3  #146 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(state, flag.flagValue(fromFlagOpt(info), state.val))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_value)  #130 (line in Coconut source)


if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def _short(flag: _coconut.typing.Union[Flag[T.Any], str], name: str, text: str, state: _Going[T.Any]) -> _Going[T.Any]:  #149 (line in Coconut source)

        if _coconut.isinstance(flag, str):  #156 (line in Coconut source)
            message = flag  #156 (line in Coconut source)
            return _wrong(state, message)  #156 (line in Coconut source)
        if text == "":  #157 (line in Coconut source)
            return _without_value(flag, f"-{name}", state)  #157 (line in Coconut source)
        # (others can go on after a flag that doesn't need a value: -xvf)
        return (  #159 (line in Coconut source)
            _short_with(flag, name, text, state)  #160 (line in Coconut source)
            if text.startswith("=") or not (isinstance)(flag.flagInfo, (FlagNone, FlagOptRare))  #161 (line in Coconut source)
            else _without_value(  #162 (line in Coconut source)
                flag, f"-{name}", state._replace(args=[f"-{text}", *state.args])))  #163 (line in Coconut source)


else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 flag, name, text, state', {"flag": '_coconut.typing.Union[Flag[T.Any], str]', "name": 'str', "text": 'str', "state": '_Going[T.Any]', "return": '_Going[T.Any]'})  #149 (line in Coconut source)
    def _short(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
        if not _coconut_match_check_2:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("message" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], str):  #156 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_args[0]  #156 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #156 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_25  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                message = _coconut_match_set_name_message  #156 (line in Coconut source)
                state = _coconut_match_set_name_state  #156 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)(state, message)  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("flag" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                if _coconut_match_args[2] == "":  #157 (line in Coconut source)
                    _coconut_match_set_name_flag = _coconut_match_args[0]  #157 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[1]  #157 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #157 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_26  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_2 = True  #157 (line in Coconut source)
            if _coconut_match_check_2:  #157 (line in Coconut source)
                flag = _coconut_match_set_name_flag  #157 (line in Coconut source)
                name = _coconut_match_set_name_name  #157 (line in Coconut source)
                state = _coconut_match_set_name_state  #157 (line in Coconut source)

                return _coconut_tail_call_of(_without_value)(flag, f"-{name}", state)  #157 (line in Coconut source)


        if not _coconut_match_check_2:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("flag" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("state" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("flag")  #159 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #159 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #159 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("state")  #159 (line in Coconut source)
                _coconut_match_set_name_flag = _coconut_match_temp_27  #159 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_28  #159 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_29  #159 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_30  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  #159 (line in Coconut source)
                    _coconut_match_check_2 = True  #159 (line in Coconut source)
            if _coconut_match_check_2:  #159 (line in Coconut source)
                flag = _coconut_match_set_name_flag  #159 (line in Coconut source)
                name = _coconut_match_set_name_name  #159 (line in Coconut source)
                text = _coconut_match_set_name_text  #159 (line in Coconut source)
                state = _coconut_match_set_name_state  #159 (line in Coconut source)

                if text.startswith("=") or not (isinstance)(flag.flagInfo, (FlagNone, FlagOptRare)):  #161 (line in Coconut source)
                    return _coconut_tail_call_of(_short_with)(flag, name, text, state)  #160 (line in Coconut source)
                return _coconut_tail_call_of(_without_value)(  #162 (line in Coconut source)
                        flag, f"-{name}", state._replace(args=[f"-{text}", *state.args]))  #163 (line in Coconut source)



        if _coconut_match_check_2 is False:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _short', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)




@_coconut_tco  #168 (line in Coconut source)
def _short_with(  #168 (line in Coconut source)
    flag: Flag[T.Any],  #169 (line in Coconut source)
    name: str,  #170 (line in Coconut source)
    text: str,  #171 (line in Coconut source)
    state: _Going[T.Any]  #172 (line in Coconut source)
    ) -> _Going[T.Any]:  #173 (line in Coconut source)
    if flag.flagInfo == FlagNone():  #176 (line in Coconut source)
        return _coconut_tail_call_of(_wrong)(state, f"Unhandled argument to flag, none expected: -{name}")  #175 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(state, flag.flagValue(text.removeprefix("="), state.val))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_short_with)  #168 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _unnamed(mode: Mode[T.Any], text: str, state: _Going[T.Any]) -> _Going[T.Any]:  #181 (line in Coconut source)
    _coconut_where_seen_0 = state.argsCount  #193 (line in Coconut source)
    _coconut_where_counted_0 = state._replace(argsCount=_coconut_where_seen_0 + 1)  #194 (line in Coconut source)


    _coconut_case_match_to_4 = argsPick(mode, _coconut_where_seen_0)  #182 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #183 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #183 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #183 (line in Coconut source)
            _coconut_case_match_check_4 = True  #183 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #183 (line in Coconut source)
        return _coconut_tail_call_of(_wrong)(  #183 (line in Coconut source)
            state,  #184 (line in Coconut source)
            f"Unhandled argument, {('none' if _coconut_where_seen_0 == 0 else f'at most {_coconut_where_seen_0}')} expected: {text}")  #185 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #187 (line in Coconut source)
            _coconut_match_set_name_arg = _coconut.unmatched  #187 (line in Coconut source)
            arg = _coconut.unmatched  #187 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #187 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #187 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_32[0]  #187 (line in Coconut source)
                _coconut_case_match_check_4 = True  #187 (line in Coconut source)
        if _coconut_case_match_check_4:  #187 (line in Coconut source)
            arg = _coconut_match_set_name_arg  #187 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #187 (line in Coconut source)
            return _coconut_tail_call_of(either)(  #187 (line in Coconut source)
                lambda message: _wrong(_coconut_where_counted_0, f"Unhandled argument, {message}: {text}"),  #188 (line in Coconut source)
                lambda x: _coconut_where_counted_0._replace(val=x),  #189 (line in Coconut source)
                arg.argValue(text, state.val))  #190 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #182 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #182 (line in Coconut source)
                _coconut.match_already_handled()  #182 (line in Coconut source)
            else:  #182 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #182 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #182 (line in Coconut source)

    raise _coconut_MatchError('match argsPick(mode, seen):', _coconut_case_match_to_4)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unnamed)  #181 (line in Coconut source)


def _args_range(mode: Mode[T.Any]) -> (_coconut.typing.Tuple[int, Maybe[int]]):  #197 (line in Coconut source)
    """How many arguments without names a mode needs, and how many it can have."""  #198 (line in Coconut source)
    first, rest = mode.modeArgs  #199 (line in Coconut source)
    required = [  #200 (line in Coconut source)
        i + 1 for i, arg in enumerate([*first, *maybeToList(rest)]) if arg.argRequire]  #201 (line in Coconut source)
    return (max([0, *required]), nothing if rest else Just(len(first)))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_args_range)  #197 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def argsPick(mode: Mode[_coconut_typevar_A_3], i: int) -> Maybe[Arg[_coconut_typevar_A_3]]:  #206 (line in Coconut source)
    """What a mode does with the i-th argument that has no name."""  #207 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_rest_0 = mode.modeArgs  #209 (line in Coconut source)


    if i < len(_coconut_where_first_0):  #208 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_first_0[i])  #208 (line in Coconut source)
    return _coconut_where_rest_0  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(argsPick)  #206 (line in Coconut source)


def _ambiguous(what: str, name: str, names: _coconut.typing.Sequence[str]) -> str:  #212 (line in Coconut source)
    return f"Ambiguous {what} '{name}', could be any of: {' '.join(names)}"  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ambiguous)  #212 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #216 (line in Coconut source)
class _coconut_union_Lookup(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_4]):  #216 (line in Coconut source)
    """
    data LookupName a = NotFound | Ambiguous [Name] | Found a
    """  #219 (line in Coconut source)

    __slots__ = ()  #216 (line in Coconut source)
    if TYPE_CHECKING:  #216 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Lookup[_coconut.typing.Any]], ...]]'  #216 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Lookup[_coconut.typing.Any]]]'  #216 (line in Coconut source)
    else:  #216 (line in Coconut source)
        _coconut_union_variants = ('NotFound', 'Ambiguous', 'Found')  #216 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Lookup = _coconut.class_named(_coconut_py_str('Lookup'))(_coconut_union_Lookup)  #216 (line in Coconut source)
class NotFound(_coconut_union_Lookup[_coconut_typevar_A_4], _coconut.collections.namedtuple("NotFound", ()), _coconut.union_variant):  #221 (line in Coconut source)
    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ()  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)

if TYPE_CHECKING:  #222 (line in Coconut source)
    class _coconut_data_fields_Ambiguous(_coconut.typing.Tuple['_coconut.typing.Sequence[str]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #222 (line in Coconut source)
        __match_args__ = ('names',)  #222 (line in Coconut source)
        def __new__(cls, names: '_coconut.typing.Sequence[str]') -> 'Ambiguous[_coconut.typing.Any]':  #222 (line in Coconut source)
            raise _coconut.NotImplementedError()  #222 (line in Coconut source)
        @_coconut.property  #222 (line in Coconut source)
        def names(self) -> '_coconut.typing.Sequence[str]':  #222 (line in Coconut source)
            raise _coconut.NotImplementedError()  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    class _coconut_data_fields_Ambiguous(_coconut.NamedTuple("Ambiguous", [("names", '_coconut.typing.Sequence[str]')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #222 (line in Coconut source)
        __slots__ = ()  #222 (line in Coconut source)
class Ambiguous(_coconut_union_Lookup[_coconut_typevar_A_4], _coconut_data_fields_Ambiguous[_coconut_typevar_A_4], _coconut.union_variant):  #222 (line in Coconut source)
    __slots__ = ()  #222 (line in Coconut source)
    _coconut_is_data = True  #222 (line in Coconut source)
    __match_args__ = ('names',)  #222 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #222 (line in Coconut source)
    def __eq__(self, other):  #222 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #222 (line in Coconut source)
    def __hash__(self):  #222 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #222 (line in Coconut source)
    if not TYPE_CHECKING:  #222 (line in Coconut source)
        names: _coconut.typing.Sequence[str]  #222 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #222 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #222 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #222 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #222 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #222 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #222 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (names,) = _coconut.data_field_getters(1)  #222 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #222 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('names',))  #222 (line in Coconut source)
if TYPE_CHECKING:  #223 (line in Coconut source)
    class _coconut_data_fields_Found(_coconut.typing.Tuple['_coconut_typevar_A_4'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #223 (line in Coconut source)
        __match_args__ = ('found',)  #223 (line in Coconut source)
        def __new__(cls, found: '_coconut_typevar_A_4'):  #223 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #223 (line in Coconut source)
        @_coconut.property  #223 (line in Coconut source)
        def found(self) -> '_coconut_typevar_A_4':  #223 (line in Coconut source)
            raise _coconut.NotImplementedError()  #223 (line in Coconut source)
else:  #223 (line in Coconut source)
    class _coconut_data_fields_Found(_coconut.NamedTuple("Found", [("found", '_coconut_typevar_A_4')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #223 (line in Coconut source)
        __slots__ = ()  #223 (line in Coconut source)
class Found(_coconut_union_Lookup[_coconut_typevar_A_4], _coconut_data_fields_Found[_coconut_typevar_A_4], _coconut.union_variant):  #223 (line in Coconut source)
    __slots__ = ()  #223 (line in Coconut source)
    _coconut_is_data = True  #223 (line in Coconut source)
    __match_args__ = ('found',)  #223 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #223 (line in Coconut source)
    def __eq__(self, other):  #223 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #223 (line in Coconut source)
    def __hash__(self):  #223 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #223 (line in Coconut source)
    if not TYPE_CHECKING:  #223 (line in Coconut source)
        found: _coconut_typevar_A_4  #223 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #223 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #223 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #223 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #223 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #223 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #223 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (found,) = _coconut.data_field_getters(1)  #223 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #223 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('found',))  #223 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    Lookup: _coconut.typing.TypeAlias = _coconut.typing.Union[NotFound[_coconut_typevar_A_4], Ambiguous[_coconut_typevar_A_4], Found[_coconut_typevar_A_4]]  #216 (line in Coconut source)
else:  #216 (line in Coconut source)
    _coconut_union_Lookup.__union_variants__ = (NotFound, Ambiguous, Found)  #216 (line in Coconut source)
    _coconut_union_Lookup.__union__ = _coconut_union_Lookup  #216 (line in Coconut source)
    Lookup = _coconut_union_Lookup  #216 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #226 (line in Coconut source)

def lookupName(names: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut_typevar_A_5])], value: str) -> Lookup[_coconut_typevar_A_5]:  #226 (line in Coconut source)
    """
    lookupName :: [([Name], a)] -> Name -> LookupName a
    -- what has a name, or else what has one that starts with it
    """  #230 (line in Coconut source)
    _coconut_where_matching_0 = lambda pred: [  #236 (line in Coconut source)
        (matched[0], x)  #237 (line in Coconut source)
        for these, x in names  #238 (line in Coconut source)
        for matched in [[*filter(pred, these),],]  #239 (line in Coconut source)
        if matched]  #240 (line in Coconut source)


    _coconut_case_match_to_5 = _coconut_where_matching_0(_coconut_complex_partial(_coconut.operator.eq, {1: value}, 2, ())) or _coconut_where_matching_0(_coconut.operator.methodcaller("startswith", value))  #231 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #232 (line in Coconut source)
    if not TYPE_CHECKING:  #232 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_5) if (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0)) else -1  #232 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #232 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #232 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 0):  #232 (line in Coconut source)
            _coconut_case_match_check_5 = True  #232 (line in Coconut source)
        if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #232 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #232 (line in Coconut source)
        return NotFound()  #232 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #233 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #233 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #233 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #233 (line in Coconut source)
                x = _coconut.unmatched  #233 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 1):  #233 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_case_match_to_5[0]  #233 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 2):  #233 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33[1]  #233 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #233 (line in Coconut source)
            if _coconut_case_match_check_5:  #233 (line in Coconut source)
                x = _coconut_match_set_name_x  #233 (line in Coconut source)
            if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #233 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(_, x)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #233 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #233 (line in Coconut source)
            return Found(x)  #233 (line in Coconut source)
    if TYPE_CHECKING:  #234 (line in Coconut source)
        _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #234 (line in Coconut source)
    several = _coconut_case_match_to_5  #234 (line in Coconut source)
    return Ambiguous([name for name, _ in several])  #234 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupName)  #226 (line in Coconut source)


__all__ = [  #244 (line in Coconut source)
    "process",  #245 (line in Coconut source)
    "argsPick",  #246 (line in Coconut source)
    "Lookup",  #247 (line in Coconut source)
    "NotFound",  #248 (line in Coconut source)
    "Ambiguous",  #249 (line in Coconut source)
    "Found",  #250 (line in Coconut source)
    "lookupName"]  #251 (line in Coconut source)

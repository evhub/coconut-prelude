#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x75c27363

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/System/Exit/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Exit: exiting the program.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import sys as _sys  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)


class _coconut_union_ExitCode(_coconut.union_base):  #11 (line in Coconut source)
    """
    data ExitCode = ExitSuccess | ExitFailure Int
    """  #14 (line in Coconut source)
    __slots__ = ()  #11 (line in Coconut source)
    if TYPE_CHECKING:  #11 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ExitSuccess], _coconut.typing.Type[ExitFailure]], ...]]'  #11 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExitCode]]'  #11 (line in Coconut source)
    else:  #11 (line in Coconut source)
        _coconut_union_variants = ('ExitSuccess', 'ExitFailure')  #11 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ExitCode = _coconut.class_named(_coconut_py_str('ExitCode'))(_coconut_union_ExitCode)  #11 (line in Coconut source)
class ExitSuccess(_coconut_union_ExitCode, _coconut.collections.namedtuple("ExitSuccess", ()), _coconut.union_variant):  #15 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ()  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

class ExitFailure(_coconut_union_ExitCode, _coconut.NamedTuple("ExitFailure", [("code", 'int')]), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('code',)  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        code: int  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #16 (line in Coconut source)


if TYPE_CHECKING:  #11 (line in Coconut source)
    ExitCode = ExitSuccess | ExitFailure  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    _coconut_union_ExitCode.__union_variants__ = (ExitSuccess, ExitFailure)  #11 (line in Coconut source)
    _coconut_union_ExitCode.__union__ = _coconut_union_ExitCode  #11 (line in Coconut source)
    ExitCode = _coconut_union_ExitCode  #11 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    def _exit_code(code: ExitCode) -> int:  #19 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #19 (line in Coconut source)
            if _coconut.isinstance(code, ExitFailure) or _coconut.isinstance(code, ExitSuccess):  #19 (line in Coconut source)
                pass  #19 (line in Coconut source)
            else:  #19 (line in Coconut source)
                _coconut.match_must_be_total(code)  #19 (line in Coconut source)
        if _coconut.isinstance(code, ExitFailure):  #21 (line in Coconut source)
            n = code.code  #21 (line in Coconut source)
            return n  #21 (line in Coconut source)
        if _coconut.isinstance(code, ExitSuccess):  #22 (line in Coconut source)
            return 0  #22 (line in Coconut source)


        raise _coconut.NotImplementedError  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    @_coconut_match_params('1 code', {"code": 'ExitCode', "return": 'int'})  #19 (line in Coconut source)
    def _exit_code(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #19 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #19 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #19 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #19 (line in Coconut source)
        if not _coconut_match_check_0:  #21 (line in Coconut source)
            if _coconut_match_args_len == 1:  #21 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #21 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ExitFailure):  #21 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ExitFailure and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, ExitFailure, 'ExitFailure', 1)  #21 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #21 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #21 (line in Coconut source)
                        if not _coconut_match_kwargs:  #21 (line in Coconut source)
                            _coconut_match_check_0 = True  #21 (line in Coconut source)
            if _coconut_match_check_0:  #21 (line in Coconut source)
                n = _coconut_match_set_name_n  #21 (line in Coconut source)

                return n  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #22 (line in Coconut source)
            if _coconut_match_args_len == 1:  #22 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #22 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ExitSuccess):  #22 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ExitSuccess and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, ExitSuccess, 'ExitSuccess', 0)  #22 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #22 (line in Coconut source)
                        if not _coconut_match_kwargs:  #22 (line in Coconut source)
                            _coconut_match_check_0 = True  #22 (line in Coconut source)
            if _coconut_match_check_0:  #22 (line in Coconut source)

                return 0  #22 (line in Coconut source)



        if _coconut_match_check_0 is False:  #19 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exit_code', _coconut_match_args, _coconut_match_kwargs)  #19 (line in Coconut source)




def _raise_exit(code: int) -> T.NoReturn:  #25 (line in Coconut source)
    raise SystemExit(code)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_exit)  #25 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def exitWith(code: ExitCode) -> IO[T.Any]:  #29 (line in Coconut source)
    """
    exitWith :: ExitCode -> IO a
    -- raises SystemExit (which can be caught, as in Haskell)
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _raise_exit(_exit_code(code)))  #34 (line in Coconut source)


#: exitFailure :: IO a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(exitWith)  #29 (line in Coconut source)


exitFailure: IO[T.Any] = exitWith(ExitFailure(1))  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)

#: exitSuccess :: IO a
exitSuccess: IO[T.Any] = exitWith(ExitSuccess())  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


def _die(msg: str) -> T.NoReturn:  #44 (line in Coconut source)
    _sys.stderr.write(msg + "\n")  #45 (line in Coconut source)
    raise SystemExit(1)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_die)  #44 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def die(msg: str) -> IO[T.Any]:  #49 (line in Coconut source)
    """
    die :: String -> IO a
    -- prints msg to stderr and exits with ExitFailure 1
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _die(msg))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(die)  #49 (line in Coconut source)


__all__ = [  #57 (line in Coconut source)
    "ExitCode",  #58 (line in Coconut source)
    "ExitSuccess",  #59 (line in Coconut source)
    "ExitFailure",  #60 (line in Coconut source)
    "exitWith",  #61 (line in Coconut source)
    "exitFailure",  #62 (line in Coconut source)
    "exitSuccess",  #63 (line in Coconut source)
    "die"]  #64 (line in Coconut source)

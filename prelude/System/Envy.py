#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x95a48e9b

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/System/Envy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Envy (the envy package): settings from environment variables, by the
fields of a data type.

    from prelude.System.Envy import decodeEnv, decodeWithDefaults

    data PGConfig(pgHost: str, pgPort: int, pgPassword: Maybe[str])

    decodeEnv(PGConfig)      # Right(PGConfig("localhost", 5432, nothing)), from PG_HOST, PG_PORT, ...
    decodeWithDefaults(PGConfig("localhost", 5432, nothing))

A field's variable is its name in capitals, with an underscore between words. A
field whose type is a Maybe (or a str?) doesn't have to have one.
To read them another way, define __fromEnv__, a static method that's given the
defaults (Nothing if there aren't any), and gives an ExceptT over IO:

    @staticmethod
    @do
    async def __fromEnv__(default: Maybe[PGConfig]) -> ExceptT[str, IO, PGConfig]:
        host = await env("PG_HOST")
        port = await (envMaybe("PG_PORT", int) .!= 5432)
        return pure(PGConfig(host, port, nothing))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import re as _re  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)

from prelude.base.classes import fmap  #28 (line in Coconut source)
from prelude.base.classes import bind  #28 (line in Coconut source)
from prelude.base.classes import noInstance  #28 (line in Coconut source)
from prelude.base.classes import pure  #28 (line in Coconut source)
from prelude.base.foldable import mapM_  #29 (line in Coconut source)
from prelude.base.foldable import traverse  #29 (line in Coconut source)
from prelude.base.instances import defines  #30 (line in Coconut source)
from prelude.base.instances import method  #30 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.base.newtype import Wrapper  #32 (line in Coconut source)
from prelude.base.show import show  #33 (line in Coconut source)
from prelude.base.types import Either  #34 (line in Coconut source)
from prelude.base.types import Just  #34 (line in Coconut source)
from prelude.base.types import Left  #34 (line in Coconut source)
from prelude.base.types import Maybe  #34 (line in Coconut source)
from prelude.base.types import Nothing  #34 (line in Coconut source)
from prelude.base.types import Right  #34 (line in Coconut source)
from prelude.base.types import Unit  #34 (line in Coconut source)
from prelude.base.types import either  #34 (line in Coconut source)
from prelude.base.types import maybe  #34 (line in Coconut source)
from prelude.base.types import nothing  #34 (line in Coconut source)
from prelude.Control.Exception import throwIO  #46 (line in Coconut source)
from prelude.Control.Exception import try_  #46 (line in Coconut source)
from prelude.Control.Monad.Except import ExceptT  #47 (line in Coconut source)
from prelude.Control.Monad.Except import runExceptT  #47 (line in Coconut source)
from prelude.System.Environment import getEnvironment  #48 (line in Coconut source)
from prelude.System.Environment import lookupEnv  #48 (line in Coconut source)
from prelude.System.Environment import setEnv  #48 (line in Coconut source)
from prelude.System.Environment import unsetEnv  #48 (line in Coconut source)
from prelude.Text.Read import readMaybe  #49 (line in Coconut source)
from prelude.typevars import TypeForm  #50 (line in Coconut source)
from prelude.util import field_types  #51 (line in Coconut source)
from prelude.util import type_parts  #51 (line in Coconut source)


class EnvVar(_coconut.NamedTuple("EnvVar", [("variableName", 'str'), ("variableValue", 'str')])):  #54 (line in Coconut source)
    """
    data EnvVar = EnvVar {variableName :: String, variableValue :: String}
    -- a variable to set, usually made with envVar
    """  #58 (line in Coconut source)


    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('variableName', 'variableValue')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        variableName: str  #54 (line in Coconut source)
        variableValue: str  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (variableName, variableValue,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('variableName', 'variableValue'))  #54 (line in Coconut source)

class EnvList(_coconut.NamedTuple("EnvList", [("variables", 'T.List[EnvVar]')])):  #61 (line in Coconut source)
    """
    newtype EnvList a = EnvList [EnvVar]
    """  #64 (line in Coconut source)


    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('variables',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        variables: T.List[EnvVar]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (variables,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('variables',))  #61 (line in Coconut source)

def makeEnv(variables: _coconut.typing.Iterable[EnvVar]) -> EnvList:  #67 (line in Coconut source)
    """
    makeEnv :: [EnvVar] -> EnvList a
    """  #70 (line in Coconut source)
    return EnvList(list(variables))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeEnv)  #67 (line in Coconut source)


class Option(_coconut.NamedTuple("Option", [("dropPrefixCount", 'int'), ("customPrefix", 'str')])):  #74 (line in Coconut source)
    """
    data Option = Option {dropPrefixCount :: Int, customPrefix :: String}
    -- how to make a field's name into a variable's: how much of its start to
    --  leave out first, and what to put before it, with an underscore
    """  #79 (line in Coconut source)


    #: defOption :: Option
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('dropPrefixCount', 'customPrefix')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        dropPrefixCount: int  #74 (line in Coconut source)
        customPrefix: str  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dropPrefixCount, customPrefix,) = _coconut.data_field_getters(2)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    def __new__(cls, dropPrefixCount: int=0, customPrefix: str=""):  #74 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (dropPrefixCount, customPrefix))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #74 (line in Coconut source)
        _field_defaults = {"dropPrefixCount": __new__.__defaults__[0], "customPrefix": __new__.__defaults__[1]}  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dropPrefixCount', 'customPrefix'))  #74 (line in Coconut source)

defOption = Option()  #83 (line in Coconut source)


# Values:


if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def toVar(x: T.Any) -> str:  #89 (line in Coconut source)
        """
    toVar :: Var a => a -> String
    -- overridden by the __toVar__ method; the inverse of fromVar
    """  #89 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        _coconut_case_x_0 = x  #95 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toVar__"):  #95 (line in Coconut source)
            return method(_coconut_case_x_0, "__toVar__")()  #95 (line in Coconut source)
        if _coconut.isinstance(x, str):  #96 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #96 (line in Coconut source)
            return str(_coconut_case_x_1)  #96 (line in Coconut source)
        if _coconut.isinstance(x, bytes):  #97 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #97 (line in Coconut source)
            return _coconut_case_x_2.decode()  #97 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #98 (line in Coconut source)
        if _coconut_case_x_3 is None or (isinstance)(_coconut_case_x_3, Nothing):  #98 (line in Coconut source)
            return ""  #98 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #99 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #99 (line in Coconut source)
            return toVar(_coconut_case_x_4)  #99 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #100 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #100 (line in Coconut source)
            return toVar(_coconut_case_x_5.unwrap())  #100 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #101 (line in Coconut source)
        return show(_coconut_case_x_6)  #101 (line in Coconut source)


else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #89 (line in Coconut source)
    def toVar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        """
    toVar :: Var a => a -> String
    -- overridden by the __toVar__ method; the inverse of fromVar
    """  #89 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #89 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #89 (line in Coconut source)
        while True:  #89 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #89 (line in Coconut source)
            if not _coconut_match_check_0:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #95 (line in Coconut source)
                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                        _coconut_match_check_0 = True  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)
                    if (defines)(x, "__toVar__"):  #95 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toVar__"))()  #95 (line in Coconut source)
                    else:  #95 (line in Coconut source)
                        _coconut_match_check_0 = False  #95 (line in Coconut source)

            if not _coconut_match_check_0:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #96 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_1, str):  #96 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)
                    x = _coconut_match_set_name_x  #96 (line in Coconut source)

                    return str(x)  #96 (line in Coconut source)

            if not _coconut_match_check_0:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #97 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_2, bytes):  #97 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    x = _coconut_match_set_name_x  #97 (line in Coconut source)

                    return _coconut_tail_call_of(x.decode)()  #97 (line in Coconut source)

            if not _coconut_match_check_0:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)
                    x = _coconut_match_set_name_x  #98 (line in Coconut source)
                    if x is None or (isinstance)(x, Nothing):  #98 (line in Coconut source)

                        return ""  #98 (line in Coconut source)
                    else:  #98 (line in Coconut source)
                        _coconut_match_check_0 = False  #98 (line in Coconut source)

            if not _coconut_match_check_0:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
                if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #99 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #99 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #99 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #99 (line in Coconut source)
                            if not _coconut_match_kwargs:  #99 (line in Coconut source)
                                _coconut_match_check_0 = True  #99 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #99 (line in Coconut source)
                            _coconut_match_check_0 = None  #99 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #99 (line in Coconut source)
                if _coconut_match_check_0:  #99 (line in Coconut source)
                    x = _coconut_match_set_name_x  #99 (line in Coconut source)

                    try:  #99 (line in Coconut source)
                        _coconut_tre_check_0 = toVar is _coconut_recursive_func_0  #99 (line in Coconut source)
                    except _coconut.NameError:  #99 (line in Coconut source)
                        _coconut_tre_check_0 = False  #99 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #99 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #99 (line in Coconut source)
                        continue  #99 (line in Coconut source)
                    else:  #99 (line in Coconut source)
                        return _coconut_tail_call_of(toVar)(x)  #99 (line in Coconut source)


            if not _coconut_match_check_0:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #100 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Wrapper):  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
                if _coconut_match_check_0:  #100 (line in Coconut source)
                    x = _coconut_match_set_name_x  #100 (line in Coconut source)

                    try:  #100 (line in Coconut source)
                        _coconut_tre_check_0 = toVar is _coconut_recursive_func_0  #100 (line in Coconut source)
                    except _coconut.NameError:  #100 (line in Coconut source)
                        _coconut_tre_check_0 = False  #100 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #100 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #100 (line in Coconut source)
                        continue  #100 (line in Coconut source)
                    else:  #100 (line in Coconut source)
                        return _coconut_tail_call_of(toVar)(x.unwrap())  #100 (line in Coconut source)


            if not _coconut_match_check_0:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_0 = True  #101 (line in Coconut source)
                if _coconut_match_check_0:  #101 (line in Coconut source)
                    x = _coconut_match_set_name_x  #101 (line in Coconut source)

                    return _coconut_tail_call_of(show)(x)  #101 (line in Coconut source)



            if not _coconut_match_check_0:  #89 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toVar', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #89 (line in Coconut source)
            return None  #89 (line in Coconut source)

    _coconut_recursive_func_0 = toVar  #89 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def fromVar(tp: TypeForm[_coconut_typevar_A_0], s: str) -> Maybe[_coconut_typevar_A_0]:  #104 (line in Coconut source)
    """
    fromVar :: Var a => String -> Maybe a
    -- given the type. A str is the whole variable, and anything else is as
    --  read reads it (a bool is True or False). Overridden by __fromVar__, a
    --  static method.
    """  #110 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #112 (line in Coconut source)


    return _coconut_tail_call_of(_from_var)(_coconut_where_origin_0, _coconut_where_args_0, s)  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromVar)  #104 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def _from_var(origin: T.Any, args: T.Tuple[T.Any, ...], s: str) -> Maybe[T.Any]:  #115 (line in Coconut source)

        _coconut_case_origin_0 = origin  #117 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__fromVar__"):  #121 (line in Coconut source)
            return method(_coconut_case_origin_0, "__fromVar__")(s)  #122 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #123 (line in Coconut source)
        if _coconut_case_origin_1 in (str, T.Any, object):  #123 (line in Coconut source)
            return Just(s)  #123 (line in Coconut source)
        _coconut_case_item_0 = origin  #124 (line in Coconut source)
        if _coconut.bool():  #124 (line in Coconut source)
            return Just(s.encode())  #124 (line in Coconut source)
        _coconut_case_item_1 = origin  #125 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #125 (line in Coconut source)
        _coconut_case_item_2 = args  #125 (line in Coconut source)
        if _coconut.bool():  #125 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #125 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #125 (line in Coconut source)
            return Just(())  #125 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_case_args_0 = _coconut_sentinel  #126 (line in Coconut source)
        if _coconut_case_origin_2 in (Maybe, Just):  #126 (line in Coconut source)
            return Just(nothing) if s == "" else fmap(Just, fromVar(_coconut_case_args_0[0] if _coconut_case_args_0 else T.Any, s))  #127 (line in Coconut source)
        _coconut_case_item_3 = origin  #128 (line in Coconut source)
        if _coconut.bool():  #128 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #128 (line in Coconut source)
            if type(None) in _coconut_case_args_1:  #128 (line in Coconut source)
                return Just(None) if s == "" else fromVar(T.Union[tuple((arg for arg in _coconut_case_args_1 if arg is not type(None)))], s)  # type: ignore  #129 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_case_args_2 = _coconut_sentinel  #130 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_origin_3, type) and (issubclass)(_coconut_case_origin_3, Wrapper):  #130 (line in Coconut source)
            return fmap(_coconut_case_origin_3, fromVar(next(iter(field_types(_coconut_case_origin_3, _coconut_case_args_2).values()), T.Any), s))  #131 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #132 (line in Coconut source)
        return readMaybe(s, _coconut_case_origin_4)  #132 (line in Coconut source)


# Reading them:


else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('0 origin, args, s', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "s": 'str', "return": 'Maybe[T.Any]'})  #115 (line in Coconut source)
    def _from_var(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_1:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #117 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #117 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #117 (line in Coconut source)
                s = _coconut_match_set_name_s  #117 (line in Coconut source)
                if (defines)(origin, "__fromVar__"):  #121 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromVar__"))(s)  #122 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_1 = False  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #123 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_9  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #123 (line in Coconut source)
                s = _coconut_match_set_name_s  #123 (line in Coconut source)
                if origin in (str, T.Any, object):  #123 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(s)  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_1 = False  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #124 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #124 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_10  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                s = _coconut_match_set_name_s  #124 (line in Coconut source)

                return _coconut_tail_call_of(Just)(s.encode())  #124 (line in Coconut source)

        if not _coconut_match_check_1:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 3:  #125 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #125 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #125 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 0):  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_match_check_1:  #125 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #125 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)

                return _coconut_tail_call_of(Just)(())  #125 (line in Coconut source)

        if not _coconut_match_check_1:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #126 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #126 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #126 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_12  #126 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_13  #126 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_14  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #126 (line in Coconut source)
                args = _coconut_match_set_name_args  #126 (line in Coconut source)
                s = _coconut_match_set_name_s  #126 (line in Coconut source)
                if origin in (Maybe, Just):  #126 (line in Coconut source)

                    if s == "":  #127 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(nothing)  #127 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(Just, fromVar(args[0] if args else T.Any, s))  #127 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_1 = False  #126 (line in Coconut source)

        if not _coconut_match_check_1:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #128 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #128 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #128 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_15  #128 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_16  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                args = _coconut_match_set_name_args  #128 (line in Coconut source)
                s = _coconut_match_set_name_s  #128 (line in Coconut source)
                if type(None) in args:  #128 (line in Coconut source)

                    if s == "":  # type: ignore  #129 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(None)  # type: ignore  #129 (line in Coconut source)
                    return _coconut_tail_call_of(fromVar)(T.Union[tuple((arg for arg in args if arg is not type(None)))], s)  # type: ignore  #129 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut_match_check_1 = False  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #130 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #130 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #130 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_17  #130 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_18  #130 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_19  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_1 = True  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #130 (line in Coconut source)
                args = _coconut_match_set_name_args  #130 (line in Coconut source)
                s = _coconut_match_set_name_s  #130 (line in Coconut source)
                if (_coconut.isinstance)(origin, type) and (issubclass)(origin, Wrapper):  #130 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(origin, fromVar(next(iter(field_types(origin, args).values()), T.Any), s))  #131 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_1 = False  #130 (line in Coconut source)

        if not _coconut_match_check_1:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #132 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_20  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_1 = True  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #132 (line in Coconut source)
                s = _coconut_match_set_name_s  #132 (line in Coconut source)

                return _coconut_tail_call_of(readMaybe)(s, origin)  #132 (line in Coconut source)






        if _coconut_match_check_1 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_var', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




if not TYPE_CHECKING:  #145 (line in Coconut source)
    def _coconut_match_default_0():  #145 (line in Coconut source)
        return str  #145 (line in Coconut source)
if TYPE_CHECKING:  #138 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #138 (line in Coconut source)
    @_coconut.typing.overload  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def env(name: str) -> ExceptT[str, IO, str]:  #138 (line in Coconut source)
        """
    env :: Var a => String -> Parser a
    -- the variable with this name, as a str unless a type is given
    """  #138 (line in Coconut source)

        _coconut_case_tp_0 = _coconut_sentinel  #145 (line in Coconut source)
        return ExceptT(  #146 (line in Coconut source)
            (fmap)(_coconut_partial(maybe, Left(f"Variable not found for: {name}"), _coconut_partial(_parsed, name, _coconut_case_tp_0)),  #148 (line in Coconut source)
            lookupEnv(name)))  #147 (line in Coconut source)


    @_coconut.typing.overload  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def env(name: str, tp: TypeForm[_coconut_typevar_A_1]) -> ExceptT[str, IO, _coconut_typevar_A_1]:  #138 (line in Coconut source)
        """
    env :: Var a => String -> Parser a
    -- the variable with this name, as a str unless a type is given
    """  #138 (line in Coconut source)

        _coconut_case_tp_0 = tp  #145 (line in Coconut source)
        return ExceptT(  #146 (line in Coconut source)
            (fmap)(_coconut_partial(maybe, Left(f"Variable not found for: {name}"), _coconut_partial(_parsed, name, _coconut_case_tp_0)),  #148 (line in Coconut source)
            lookupEnv(name)))  #147 (line in Coconut source)


    @_coconut_tco  #138 (line in Coconut source)
    def env(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """
    env :: Var a => String -> Parser a
    -- the variable with this name, as a str unless a type is given
    """  #138 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #138 (line in Coconut source)
    def env(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """
    env :: Var a => String -> Parser a
    -- the variable with this name, as a str unless a type is given
    """  #138 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        if not _coconut_match_check_2:  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #145 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #145 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_21  #145 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_22 is _coconut_sentinel:  #145 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_default_0()  #145 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_22  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                    _coconut_match_check_2 = True  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)
                name = _coconut_match_set_name_name  #145 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #145 (line in Coconut source)

                return _coconut_tail_call_of(ExceptT)(  #146 (line in Coconut source)
                    (fmap)(_coconut_partial(maybe, Left(f"Variable not found for: {name}"), _coconut_partial(_parsed, name, tp)),  #148 (line in Coconut source)
                    lookupEnv(name)))  #147 (line in Coconut source)



        if _coconut_match_check_2 is False:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def env[A]', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)




@_coconut_tco  #152 (line in Coconut source)
def _parsed(name: str, tp: T.Any, s: str) -> Either[str, T.Any]:  #152 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #153 (line in Coconut source)
        Left(  #154 (line in Coconut source)
            f"Parse failure: could not parse variable {show(name)} into type {_type_name(tp)}"),  #155 (line in Coconut source)
        Right,  #157 (line in Coconut source)
        fromVar(tp, s))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #152 (line in Coconut source)


def _type_name(tp: T.Any) -> str:  #162 (line in Coconut source)
    return tp.__name__ if (_coconut.isinstance)(tp, type) else str(tp)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #162 (line in Coconut source)


if not TYPE_CHECKING:  #172 (line in Coconut source)
    def _coconut_match_default_1():  #172 (line in Coconut source)
        return str  #172 (line in Coconut source)
if TYPE_CHECKING:  #165 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #165 (line in Coconut source)
    @_coconut.typing.overload  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def envMaybe(name: str) -> ExceptT[str, IO, Maybe[str]]:  #165 (line in Coconut source)
        """
    envMaybe :: Var a => String -> Parser (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #165 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #165 (line in Coconut source)
    @_coconut.typing.overload  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def envMaybe(name: str, tp: TypeForm[_coconut_typevar_A_2]) -> ExceptT[str, IO, Maybe[_coconut_typevar_A_2]]:  #165 (line in Coconut source)
        """
    envMaybe :: Var a => String -> Parser (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #165 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def envMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """
    envMaybe :: Var a => String -> Parser (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #165 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #165 (line in Coconut source)
    def envMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """
    envMaybe :: Var a => String -> Parser (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #165 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_3:  #172 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #172 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_23  #172 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_24 is _coconut_sentinel:  #172 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_default_1()  #172 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_24  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_3 = True  #172 (line in Coconut source)
            if _coconut_match_check_3:  #172 (line in Coconut source)
                name = _coconut_match_set_name_name  #172 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #172 (line in Coconut source)

                return _coconut_tail_call_of(ExceptT)(  #172 (line in Coconut source)
                    (fmap)(lambda found: Right((bind)(found, _coconut_partial(fromVar, tp))), lookupEnv(name)))  #173 (line in Coconut source)





        if _coconut_match_check_3 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def envMaybe[A]', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




@_coconut_tco  #180 (line in Coconut source)
def _coconut_op_U2e_U21_U3d(parser: ExceptT[str, IO, Maybe[T.Any]],  #181 (line in Coconut source)
    default: T.Any) -> ExceptT[str, IO, T.Any]:  #182 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(parser.__fmap__)(_coconut_partial(maybe, default, ident))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #180 (line in Coconut source)


def envVar(name: str, x: T.Any) -> EnvVar:  #189 (line in Coconut source)
    """
    (.=) :: Var a => String -> a -> EnvVar
    -- (.= is one of Coconut's own operators)
    """  #193 (line in Coconut source)
    return EnvVar(name, toVar(x))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envVar)  #189 (line in Coconut source)


def _variable(option: Option, field: str) -> str:  #197 (line in Coconut source)
    """The name of the variable for a field."""  #198 (line in Coconut source)
    name = field[option.dropPrefixCount:]  #199 (line in Coconut source)
    words = name[:1].lower() + name[1:]  #200 (line in Coconut source)
    # as in envy, the letter after a capital is part of its word, whatever it is
    snake = _re.sub("[A-Z].?", lambda m: "_" + m[0], words).upper()  #202 (line in Coconut source)
    return f"{option.customPrefix.upper()}_{snake}" if option.customPrefix else snake  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variable)  #197 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def gFromEnvCustom(  #206 (line in Coconut source)
    option: Option,  #207 (line in Coconut source)
    tp: T.Type[_coconut_typevar_A_3],  #208 (line in Coconut source)
    default: Maybe[_coconut_typevar_A_3]=nothing  #209 (line in Coconut source)
    ) -> ExceptT[str, IO, _coconut_typevar_A_3]:  #210 (line in Coconut source)
    """
    gFromEnvCustom :: (Generic a, GFromEnv (Rep a)) => Option -> Maybe a -> Parser a
    -- a data type from the variables for its fields, or the default's ones
    """  #214 (line in Coconut source)
    origin, args = type_parts(tp)  #215 (line in Coconut source)
    if not (hasattr)(origin, "_fields"):  #216 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("FromEnv", origin)  #217 (line in Coconut source)
    fields = (  #218 (line in Coconut source)
        (list)(  #221 (line in Coconut source)
        (field_types(origin, args))  #219 (line in Coconut source)
        .items()))  #220 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: origin(*xs), traverse(_coconut_partial(_field, option, default), fields))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gFromEnvCustom)  #206 (line in Coconut source)


if TYPE_CHECKING:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def _field(option: Option, default: Maybe[T.Any], field: (_coconut.typing.Tuple[str, T.Any])) -> ExceptT[str, IO, T.Any]:  #226 (line in Coconut source)
        """The parser of a field, given its name and type."""  #226 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #226 (line in Coconut source)
            if _coconut.isinstance(default, _coconut.unhandled_data_type(Just, 1)[0] or Just) and _coconut.isinstance(default, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #226 (line in Coconut source)
                pass  #226 (line in Coconut source)
            elif _coconut.isinstance(default, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #226 (line in Coconut source)
                _coconut.match_unhandled(default)  #226 (line in Coconut source)
                if _coconut.isinstance(field, _coconut.tuple) and _coconut.len(field) == 2:  #226 (line in Coconut source)
                    pass  #226 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(field, field if not _coconut.isinstance(field, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #226 (line in Coconut source)
            elif _coconut.isinstance(default, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #226 (line in Coconut source)
                _coconut.match_unhandled(default)  #226 (line in Coconut source)
                if _coconut.isinstance(field, _coconut.tuple) and _coconut.len(field) == 2:  #226 (line in Coconut source)
                    pass  #226 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(field, field if not _coconut.isinstance(field, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #226 (line in Coconut source)
            else:  #226 (line in Coconut source)
                _coconut.match_must_be_total(default)  #226 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        _coconut_case_item_4 = default  #233 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((field,)))  #233 (line in Coconut source)
        _coconut_case_item_5 = field  #233 (line in Coconut source)
        if _coconut.bool():  #233 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #233 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #233 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #233 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_4))[0]  #233 (line in Coconut source)
            _coconut_case_name_0 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #233 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #233 (line in Coconut source)
            return ((_coconut_op_U2e_U21_U3d)(envMaybe(_variable(option, _coconut_case_name_0), _coconut_case_tp_1), getattr(x, _coconut_case_name_0)))  #234 (line in Coconut source)
        _coconut_case_item_6 = default  #236 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #236 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((field,)))  #236 (line in Coconut source)
        _coconut_case_item_7 = field  #236 (line in Coconut source)
        if _coconut.bool():  #236 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_1)  #236 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #236 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #236 (line in Coconut source)
            _coconut_case_name_1 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #236 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #236 (line in Coconut source)
            _coconut_where_variable_0 = _variable(option, _coconut_case_name_1)  #243 (line in Coconut source)
            _coconut_where_absent_0 = fromVar(_coconut_case_tp_2, "") if _is_optional(*type_parts(_coconut_case_tp_2)) else nothing  #244 (line in Coconut source)


            return env(_coconut_where_variable_0, _coconut_case_tp_2) if (isinstance)(_coconut_where_absent_0, Nothing) else ExceptT(  #240 (line in Coconut source)
                (fmap)(_coconut_partial(maybe, Right(_coconut_where_absent_0.x), _coconut_partial(_parsed, _coconut_where_variable_0, _coconut_case_tp_2)), lookupEnv(_coconut_where_variable_0)))  #241 (line in Coconut source)

        raise _coconut.NotImplementedError  #226 (line in Coconut source)
else:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    @_coconut_match_params('3 option, default, field', {"option": 'Option', "default": 'Maybe[T.Any]', "field": '(_coconut.typing.Tuple[str, T.Any])', "return": 'ExceptT[str, IO, T.Any]'})  #226 (line in Coconut source)
    def _field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
        """The parser of a field, given its name and type."""  #226 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        if not _coconut_match_check_4:  #233 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("option" not in _coconut_match_kwargs):  #233 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_args[0]  #233 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #233 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2]  #233 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_25, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 2):  #233 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, Just, 'Just', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_26[0]  #233 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_26[1]  #233 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #233 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_4 = True  #233 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #233 (line in Coconut source)
                        _coconut_match_check_4 = None  #233 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_25, Just, 'Just', 1, ())  #233 (line in Coconut source)
            if _coconut_match_check_4:  #233 (line in Coconut source)
                option = _coconut_match_set_name_option  #233 (line in Coconut source)
                x = _coconut_match_set_name_x  #233 (line in Coconut source)
                name = _coconut_match_set_name_name  #233 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #233 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #233 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(option, Just(x), (name, tp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #233 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U2e_U21_U3d))(envMaybe(_variable(option, name), tp), getattr(x, name))  #234 (line in Coconut source)

        if not _coconut_match_check_4:  #236 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("option" not in _coconut_match_kwargs):  #236 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #236 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #236 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_28, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) and ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 2):  #236 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_29[0]  #236 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_29[1]  #236 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_4 = True  #236 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #236 (line in Coconut source)
                        _coconut_match_check_4 = None  #236 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_28, Nothing, 'Nothing', 0, ())  #236 (line in Coconut source)
            if _coconut_match_check_4:  #236 (line in Coconut source)
                option = _coconut_match_set_name_option  #236 (line in Coconut source)
                name = _coconut_match_set_name_name  #236 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #236 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #236 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(option, Nothing(), (name, tp))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #236 (line in Coconut source)

                _coconut_where_variable_0 = _variable(option, name)  #243 (line in Coconut source)
                _coconut_where_absent_0 = fromVar(tp, "") if _is_optional(*type_parts(tp)) else nothing  #244 (line in Coconut source)


                if (isinstance)(_coconut_where_absent_0, Nothing):  #240 (line in Coconut source)
                    return _coconut_tail_call_of(env)(_coconut_where_variable_0, tp)  #240 (line in Coconut source)
                return _coconut_tail_call_of(ExceptT)(  #240 (line in Coconut source)
                    (fmap)(_coconut_partial(maybe, Right(_coconut_where_absent_0.x), _coconut_partial(_parsed, _coconut_where_variable_0, tp)), lookupEnv(_coconut_where_variable_0)))  #241 (line in Coconut source)


        if not _coconut_match_check_4:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #226 (line in Coconut source)




def _is_optional(origin: T.Any, args: T.Tuple[T.Any, ...]) -> bool:  #247 (line in Coconut source)
    return origin in (Maybe, Just) or origin is T.Union and type(None) in args  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #247 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #255 (line in Coconut source)
def fromEnv(tp: T.Type[_coconut_typevar_A_4], default: Maybe[_coconut_typevar_A_4]=nothing) -> ExceptT[str, IO, _coconut_typevar_A_4]:  #251 (line in Coconut source)
    """
    fromEnv :: FromEnv a => Maybe a -> Parser a
    -- overridden by __fromEnv__, a static method that's given the default
    """  #255 (line in Coconut source)
    if (defines)(tp, "__fromEnv__"):  #257 (line in Coconut source)
        return _coconut_tail_call_of(method(tp, "__fromEnv__"))(default)  #257 (line in Coconut source)
    return _coconut_tail_call_of(gFromEnvCustom)(defOption, tp, default)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEnv)  #251 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def runEnv(parser: ExceptT[str, IO, _coconut_typevar_A_5]) -> IO[Either[str, _coconut_typevar_A_5]]:  #262 (line in Coconut source)
    """
    runEnv :: Parser a -> IO (Either String a)
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(runExceptT)(parser)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEnv)  #262 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def decodeEnv(tp: T.Type[_coconut_typevar_A_6]) -> IO[Either[str, _coconut_typevar_A_6]]:  #269 (line in Coconut source)
    """
    decodeEnv :: FromEnv a => IO (Either String a)
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(runEnv)(fromEnv(tp))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeEnv)  #269 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def decode(tp: T.Type[_coconut_typevar_A_7]) -> IO[Maybe[_coconut_typevar_A_7]]:  #276 (line in Coconut source)
    """
    decode :: FromEnv a => IO (Maybe a)
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(decodeEnv(tp).__fmap__)(_coconut_partial(either, const(nothing), Just))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #276 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def decodeWithDefaults(default: _coconut_typevar_A_8) -> IO[_coconut_typevar_A_8]:  #283 (line in Coconut source)
    """
    decodeWithDefaults :: FromEnv a => a -> IO a
    -- with the default's fields for the variables that aren't there
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runEnv(fromEnv(type(default), Just(default))), _coconut_partial(either,  #288 (line in Coconut source)
        _coconut_base_compose(ValueError, (throwIO, 0, False)), pure))  #289 (line in Coconut source)


# Setting them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWithDefaults)  #283 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def toEnv(x: T.Any) -> EnvList:  #296 (line in Coconut source)
        """
    toEnv :: ToEnv a => a -> EnvList a
    -- overridden by the __toEnv__ method; the variables that fromEnv would
    --  read a data type's fields from
    """  #296 (line in Coconut source)

        _coconut_case_x_7 = x  #303 (line in Coconut source)
        if (defines)(_coconut_case_x_7, "__toEnv__"):  #303 (line in Coconut source)
            return method(_coconut_case_x_7, "__toEnv__")()  #303 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #304 (line in Coconut source)
        if (hasattr)(_coconut_case_x_8, "_fields"):  #304 (line in Coconut source)
            return EnvList(  #305 (line in Coconut source)
                [envVar(_variable(defOption, name), getattr(_coconut_case_x_8, name)) for name in _coconut_case_x_8._fields])  #306 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #308 (line in Coconut source)
        return noInstance("ToEnv", _coconut_case_x_9)  #308 (line in Coconut source)


else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'EnvList'})  #296 (line in Coconut source)
    def toEnv(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
        """
    toEnv :: ToEnv a => a -> EnvList a
    -- overridden by the __toEnv__ method; the variables that fromEnv would
    --  read a data type's fields from
    """  #296 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #296 (line in Coconut source)
        if not _coconut_match_check_5:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #303 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_5 = True  #303 (line in Coconut source)
            if _coconut_match_check_5:  #303 (line in Coconut source)
                x = _coconut_match_set_name_x  #303 (line in Coconut source)
                if (defines)(x, "__toEnv__"):  #303 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toEnv__"))()  #303 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut_match_check_5 = False  #303 (line in Coconut source)

        if not _coconut_match_check_5:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #304 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #304 (line in Coconut source)
                if not _coconut_match_kwargs:  #304 (line in Coconut source)
                    _coconut_match_check_5 = True  #304 (line in Coconut source)
            if _coconut_match_check_5:  #304 (line in Coconut source)
                x = _coconut_match_set_name_x  #304 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #304 (line in Coconut source)

                    return EnvList(  #305 (line in Coconut source)
                        [envVar(_variable(defOption, name), getattr(x, name)) for name in x._fields])  #306 (line in Coconut source)
                else:  #304 (line in Coconut source)
                    _coconut_match_check_5 = False  #304 (line in Coconut source)

        if not _coconut_match_check_5:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #308 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #308 (line in Coconut source)
                if not _coconut_match_kwargs:  #308 (line in Coconut source)
                    _coconut_match_check_5 = True  #308 (line in Coconut source)
            if _coconut_match_check_5:  #308 (line in Coconut source)
                x = _coconut_match_set_name_x  #308 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToEnv", x)  #308 (line in Coconut source)



        if _coconut_match_check_5 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toEnv', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




@_coconut_tco  #311 (line in Coconut source)
def _setting(func: _coconut.typing.Callable[[EnvVar], IO[Unit]], variables: EnvList) -> IO[Either[str, Unit]]:  #311 (line in Coconut source)
    # (Windows' names are checked before the system is asked)
    return _coconut_tail_call_of((fmap))(  #313 (line in Coconut source)
        _coconut_partial(either, _coconut_base_compose(str, (Left, 0, False)), Right),  #314 (line in Coconut source)
        try_(mapM_(func, variables.variables), (OSError, ValueError)))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_setting)  #311 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def setEnvironment(variables: EnvList) -> IO[Either[str, Unit]]:  #318 (line in Coconut source)
    """
    setEnvironment :: EnvList a -> IO (Either String ())
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(_setting)(lambda v: setEnv(v.variableName, v.variableValue), variables)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnvironment)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def setEnvironment_(x: T.Any) -> IO[Either[str, Unit]]:  #325 (line in Coconut source)
    """
    setEnvironment' :: ToEnv a => a -> IO (Either String ())
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(setEnvironment)(toEnv(x))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnvironment_)  #325 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def unsetEnvironment(variables: EnvList) -> IO[Either[str, Unit]]:  #332 (line in Coconut source)
    """
    unsetEnvironment :: EnvList a -> IO (Either String ())
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(_setting)(lambda v: unsetEnv(v.variableName), variables)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsetEnvironment)  #332 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def unsetEnvironment_(x: T.Any) -> IO[Either[str, Unit]]:  #339 (line in Coconut source)
    """
    unsetEnvironment' :: ToEnv a => a -> IO (Either String ())
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(unsetEnvironment)(toEnv(x))  #343 (line in Coconut source)


#: showEnv :: IO ()
#: -- prints every variable
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsetEnvironment_)  #339 (line in Coconut source)


showEnv: IO[Unit] = (bind)(getEnvironment, _coconut_partial(mapM_, print))  #348 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #348 (line in Coconut source)


__all__ = [  #351 (line in Coconut source)
    "EnvVar",  #352 (line in Coconut source)
    "EnvList",  #353 (line in Coconut source)
    "makeEnv",  #354 (line in Coconut source)
    "Option",  #355 (line in Coconut source)
    "defOption",  #356 (line in Coconut source)
    "toVar",  #357 (line in Coconut source)
    "fromVar",  #358 (line in Coconut source)
    "env",  #359 (line in Coconut source)
    "envMaybe",  #360 (line in Coconut source)
    "gFromEnvCustom",  #361 (line in Coconut source)
    "fromEnv",  #362 (line in Coconut source)
    "runEnv",  #363 (line in Coconut source)
    "decodeEnv",  #364 (line in Coconut source)
    "decode",  #365 (line in Coconut source)
    "decodeWithDefaults",  #366 (line in Coconut source)
    "toEnv",  #367 (line in Coconut source)
    "setEnvironment",  #368 (line in Coconut source)
    "setEnvironment_",  #369 (line in Coconut source)
    "unsetEnvironment",  #370 (line in Coconut source)
    "unsetEnvironment_",  #371 (line in Coconut source)
    "showEnv",  #372 (line in Coconut source)
    "envVar"]  #373 (line in Coconut source)

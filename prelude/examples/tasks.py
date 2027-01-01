#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x312d6a0f

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/examples/tasks.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A queue of tasks in a PostgreSQL database, for any number of workers in any
number of programs: a worker locks the task that it's doing, and the others
skip it, so each task is done once, and if a worker dies in the middle of one,
another can have it. What a task is about is JSON, as is its result.

    python -m prelude.examples.tasks "host=localhost user=postgres" add total '{"numbers": [1, 2, 3]}'
    python -m prelude.examples.tasks "host=localhost user=postgres" add greet '{"name": "Ann"}'
    python -m prelude.examples.tasks "host=localhost user=postgres" work 4
    python -m prelude.examples.tasks "host=localhost user=postgres" list
    python -m prelude.examples.tasks "host=localhost user=postgres" about name
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #16 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #17 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #17 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U2a_U3e  #17 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #17 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #17 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #24 (line in Coconut source)
from prelude.Control.Concurrent.Async import replicateConcurrently  #25 (line in Coconut source)
from prelude.Control.Exception import evaluate  #26 (line in Coconut source)
from prelude.Control.Exception import try_  #26 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #27 (line in Coconut source)
from prelude.Data.Aeson import Value  #28 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #28 (line in Coconut source)
from prelude.Data.Aeson import encode  #28 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #28 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #28 (line in Coconut source)
from prelude.Database.Esqueleto import Entity  #29 (line in Coconut source)
from prelude.Database.Esqueleto import SqlPersistT  #29 (line in Coconut source)
from prelude.Database.Esqueleto import SqlQuery  #29 (line in Coconut source)
from prelude.Database.Esqueleto import asc  #29 (line in Coconut source)
from prelude.Database.Esqueleto import entityFields  #29 (line in Coconut source)
from prelude.Database.Esqueleto import from_  #29 (line in Coconut source)
from prelude.Database.Esqueleto import insert_  #29 (line in Coconut source)
from prelude.Database.Esqueleto import isNothing  #29 (line in Coconut source)
from prelude.Database.Esqueleto import limit  #29 (line in Coconut source)
from prelude.Database.Esqueleto import migrateModels  #29 (line in Coconut source)
from prelude.Database.Esqueleto import orderBy  #29 (line in Coconut source)
from prelude.Database.Esqueleto import runMigrationSilent  #29 (line in Coconut source)
from prelude.Database.Esqueleto import runSqlPool  #29 (line in Coconut source)
from prelude.Database.Esqueleto import select  #29 (line in Coconut source)
from prelude.Database.Esqueleto import selectOne  #29 (line in Coconut source)
from prelude.Database.Esqueleto import update  #29 (line in Coconut source)
from prelude.Database.Esqueleto import set_  #29 (line in Coconut source)
from prelude.Database.Esqueleto import where_  #29 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3d_U3d_U2e  #49 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3c_U2e  #49 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U3d_U2e  #49 (line in Coconut source)
from prelude.Database.Esqueleto import _coconut_op_U2b_U3d_U2e  #49 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import forUpdateOf  #55 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL import skipLocked  #55 (line in Coconut source)
from prelude.Database.Esqueleto.PostgreSQL.JSON import hasKey  #56 (line in Coconut source)
from prelude.Database.Persist.Postgresql import ConnectionPool  #57 (line in Coconut source)
from prelude.Database.Persist.Postgresql import withPostgresqlPool  #57 (line in Coconut source)
from prelude.Options.Applicative import Parser  #58 (line in Coconut source)
from prelude.Options.Applicative import auto  #58 (line in Coconut source)
from prelude.Options.Applicative import command  #58 (line in Coconut source)
from prelude.Options.Applicative import eitherReader  #58 (line in Coconut source)
from prelude.Options.Applicative import argument  #58 (line in Coconut source)
from prelude.Options.Applicative import execParser  #58 (line in Coconut source)
from prelude.Options.Applicative import helper  #58 (line in Coconut source)
from prelude.Options.Applicative import hsubparser  #58 (line in Coconut source)
from prelude.Options.Applicative import info  #58 (line in Coconut source)
from prelude.Options.Applicative import metavar  #58 (line in Coconut source)
from prelude.Options.Applicative import progDesc  #58 (line in Coconut source)
from prelude.Options.Applicative import strArgument  #58 (line in Coconut source)


class Task(_coconut.NamedTuple("Task", [("kind", 'str'), ("details", 'Value'), ("result", 'Maybe[Value]'), ("failures", 'int')])):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('kind', 'details', 'result', 'failures')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        kind: str  #74 (line in Coconut source)
        details: Value  #74 (line in Coconut source)
        result: Maybe[Value]  #74 (line in Coconut source)
        failures: int  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, details, result, failures,) = _coconut.data_field_getters(4)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    def __new__(cls,  #74 (line in Coconut source)
        kind: str,  #75 (line in Coconut source)
        details: Value,  #76 (line in Coconut source)
        result: Maybe[Value]=nothing,  #77 (line in Coconut source)
        failures: int=0):  #78 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (kind, details, result, failures))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #74 (line in Coconut source)
        _field_defaults = {"result": __new__.__defaults__[0], "failures": __new__.__defaults__[1]}  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'details', 'result', 'failures'))  #74 (line in Coconut source)


F = entityFields(Task)  #82 (line in Coconut source)


# What tasks do:


class Numbers(_coconut.NamedTuple("Numbers", [("numbers", '_coconut.typing.Sequence[int]')])):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('numbers',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        numbers: _coconut.typing.Sequence[int]  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (numbers,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('numbers',))  #88 (line in Coconut source)


class Person(_coconut.NamedTuple("Person", [("name", 'str')])):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('name',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        name: str  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #91 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def perform(kind: str, details: Value) -> Value:  #94 (line in Coconut source)
        """The result of a task, or an exception."""  #94 (line in Coconut source)

        if kind == "total":  #97 (line in Coconut source)
            return toJSON(sum(parsed(Numbers, details).numbers))  #97 (line in Coconut source)
        if kind == "greet":  #98 (line in Coconut source)
            return toJSON(f"Hello, {parsed(Person, details).name}!")  #98 (line in Coconut source)
        raise ValueError(f"no such kind of task: {kind}")  #100 (line in Coconut source)


else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('0 kind, details', {"kind": 'str', "details": 'Value', "return": 'Value'})  #94 (line in Coconut source)
    def perform(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """The result of a task, or an exception."""  #94 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #94 (line in Coconut source)
        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("details" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                if _coconut_match_args[0] == "total":  #97 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("details")  #97 (line in Coconut source)
                    _coconut_match_set_name_details = _coconut_match_temp_0  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                details = _coconut_match_set_name_details  #97 (line in Coconut source)

                return _coconut_tail_call_of(toJSON)(sum(parsed(Numbers, details).numbers))  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("details" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                if _coconut_match_args[0] == "greet":  #98 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("details")  #98 (line in Coconut source)
                    _coconut_match_set_name_details = _coconut_match_temp_1  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                details = _coconut_match_set_name_details  #98 (line in Coconut source)

                return _coconut_tail_call_of(toJSON)(f"Hello, {parsed(Person, details).name}!")  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #99 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[0]  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #99 (line in Coconut source)

                raise ValueError(f"no such kind of task: {kind}")  #100 (line in Coconut source)



        if _coconut_match_check_0 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def perform', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def parsed(tp: type[_coconut_typevar_A_0], details: Value) -> _coconut_typevar_A_0:  #103 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #103 (line in Coconut source)
        error, ident, parseJSON(tp, details))  #104 (line in Coconut source)


# The queue:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #103 (line in Coconut source)


@do  #111 (line in Coconut source)
@_coconut_lazy_annotated  #112 (line in Coconut source)
async def next_task() -> SqlQuery[T.Any]:  #112 (line in Coconut source)
    """The first task that isn't done, that no other worker is doing, and that hasn't failed three times."""  #113 (line in Coconut source)
    task = await from_(Task)  #114 (line in Coconut source)
    await where_(isNothing(task.result), (_coconut_op_U3c_U2e)(task.failures, 3))  #115 (line in Coconut source)
    await orderBy([asc(task.failures), asc(task.Id)])  #116 (line in Coconut source)
    await limit(1)  #117 (line in Coconut source)
    await forUpdateOf(task, skipLocked)  #118 (line in Coconut source)
    return pure(task)  #119 (line in Coconut source)



@do  #122 (line in Coconut source)
@_coconut_lazy_annotated  #123 (line in Coconut source)
async def do_one() -> SqlPersistT[bool]:  #123 (line in Coconut source)
    """Does a task, if there is one. It stays locked until this transaction ends."""  #124 (line in Coconut source)
    found = await selectOne(next_task())  #125 (line in Coconut source)
    return maybe(pure(False), did, found)  #126 (line in Coconut source)



@do  #129 (line in Coconut source)
@_coconut_lazy_annotated  #130 (line in Coconut source)
async def did(row: Entity[Task]) -> SqlPersistT[bool]:  #130 (line in Coconut source)
    task = row.entityVal  #131 (line in Coconut source)
    result = await liftIO(try_(evaluate(lambda: perform(task.kind, task.details))))  #132 (line in Coconut source)
    await update(  #133 (line in Coconut source)
        Task, lambda t: (_coconut_op_U3e_U3e_U3e)(set_(t, [outcome(result),]), where_((_coconut_op_U3d_U3d_U2e)(t.Id, row.entityKey))))  #134 (line in Coconut source)
    return pure(True)  #136 (line in Coconut source)



if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def outcome(result: Either[Exception, Value]) -> T.Any:  #139 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #139 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #139 (line in Coconut source)
                pass  #139 (line in Coconut source)
            else:  #139 (line in Coconut source)
                _coconut.match_must_be_total(result)  #139 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #141 (line in Coconut source)
            return (_coconut_op_U2b_U3d_U2e)(F.failures, 1)  #141 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #142 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #142 (line in Coconut source)
            return (_coconut_op_U3d_U2e)(F.result, Just(x))  #142 (line in Coconut source)


        raise _coconut.NotImplementedError  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[Exception, Value]', "return": 'T.Any'})  #139 (line in Coconut source)
    def outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        if not _coconut_match_check_1:  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #141 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_1 = True  #141 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #141 (line in Coconut source)
                        _coconut_match_check_1 = None  #141 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U2b_U3d_U2e))(F.failures, 1)  #141 (line in Coconut source)

        if not _coconut_match_check_1:  #142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #142 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_1 = True  #142 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #142 (line in Coconut source)
                        _coconut_match_check_1 = None  #142 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Right, 'Right', 1, ())  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)
                x = _coconut_match_set_name_x  #142 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3d_U2e))(F.result, Just(x))  #142 (line in Coconut source)



        if not _coconut_match_check_1:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def outcome', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #139 (line in Coconut source)




@_coconut_tco  #145 (line in Coconut source)
def work(pool: ConnectionPool, so_far: int=0) -> IO[int]:  #145 (line in Coconut source)
    """Does tasks until there are none left, and says how many it did."""  #146 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(runSqlPool(do_one(), pool),  #147 (line in Coconut source)
        (lambda found: work(pool, so_far + 1) if found else IO.__pure__(so_far)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(work)  #145 (line in Coconut source)


@do  #152 (line in Coconut source)
@_coconut_lazy_annotated  #153 (line in Coconut source)
async def about(key: str) -> SqlQuery[T.Any]:  #153 (line in Coconut source)
    """The tasks whose details have a key."""  #154 (line in Coconut source)
    task = await from_(Task)  #155 (line in Coconut source)
    await where_((hasKey)(task.details, key))  #156 (line in Coconut source)
    await orderBy([asc(task.Id),])  #157 (line in Coconut source)
    return pure(task)  #158 (line in Coconut source)


# Commands:


#: What a command does: the lines to write, or what's wrong.

if TYPE_CHECKING:  #165 (line in Coconut source)
    Command = _coconut.TypeAliasType("Command", '_coconut.typing.Callable[[ConnectionPool], IO[T.List[str]]]')  # type: _coconut.typing.TypeAlias  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    Command = _coconut_type_alias('Command', '_coconut.typing.Callable[[ConnectionPool], IO[T.List[str]]]', _coconut.globals())  #165 (line in Coconut source)



def add(kind: str, details: Value) -> Command:  #168 (line in Coconut source)
    return lambda pool: runSqlPool(insert_(Task(kind, details)), pool).__fmap__(const([]))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #168 (line in Coconut source)


def work_together(n: int) -> Command:  #172 (line in Coconut source)
    return lambda pool: replicateConcurrently(n, work(pool)).__fmap__(  #173 (line in Coconut source)
        lambda done: [f"did {sum(done)} tasks",])  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(work_together)  #172 (line in Coconut source)


def list_tasks(query: SqlQuery[T.Any]) -> Command:  #178 (line in Coconut source)
    return lambda pool: runSqlPool(select(query), pool).__fmap__(_coconut_base_compose(_coconut_builtin_partial(map, described), (list, 0, False)))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_tasks)  #178 (line in Coconut source)


def described(row: Entity[Task]) -> str:  #182 (line in Coconut source)
    _coconut_where_task_0 = row.entityVal  #184 (line in Coconut source)
    _coconut_where_state_0 = maybe(  #185 (line in Coconut source)
        f"failed {_coconut_where_task_0.failures} times" if _coconut_where_task_0.failures else "waiting",  #186 (line in Coconut source)
        _coconut_base_compose(encode, (((lambda _coconut_obj: _coconut_obj.decode()) if TYPE_CHECKING else _coconut.operator.methodcaller("decode")), 0, False)),  #187 (line in Coconut source)
        _coconut_where_task_0.result)  #188 (line in Coconut source)


    return f"{_coconut_where_task_0.kind} {encode(_coconut_where_task_0.details).decode()}: {_coconut_where_state_0}"  #183 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(described)  #182 (line in Coconut source)


everything: SqlQuery[T.Any] = (_coconut_op_U3e_U3e_U3e_U3d)(from_(Task),  #192 (line in Coconut source)
    (lambda task: (_coconut_op_U3e_U3e_U3e)(orderBy([asc(task.Id),]), pure(task))))  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)

json_arg = argument(eitherReader(_coconut_partial(eitherDecode, Value)), metavar("JSON"))  #196 (line in Coconut source)

commands: Parser = hsubparser(mconcat([command(name, info(parser, progDesc(what))) for name, parser, what in [  #198 (line in Coconut source)
    ("add", (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(add), strArgument(metavar("KIND"))), json_arg), "Add a task"),  #199 (line in Coconut source)
    ("work", (_coconut_op_U3c_U24_U3e)(work_together, argument(auto, metavar("WORKERS"))), "Do every task"),  #200 (line in Coconut source)
    ("list", pure(list_tasks(everything)), "List the tasks and their results"), (  #201 (line in Coconut source)
        "about",  #203 (line in Coconut source)
        (_coconut_op_U3c_U24_U3e)((_coconut_base_compose(about, (list_tasks, 0, False))), strArgument(metavar("KEY"))),  #204 (line in Coconut source)
        "List the tasks with a key")]]))  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def run(server: str, what: Command) -> IO[Unit]:  #210 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(withPostgresqlPool(server, 8, lambda pool: ((_coconut_op_U3e_U3e_U3e)(  #211 (line in Coconut source)
        runSqlPool(runMigrationSilent(migrateModels([Task,])), pool), what(pool)))),  #212 (line in Coconut source)
        _coconut_partial(mapM_, putStrLn))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #210 (line in Coconut source)


arguments: Parser = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(run), strArgument(metavar("CONNECTION"))), commands)  #216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)

main: IO[Unit] = ((_coconut_op_U3e_U3e_U3e_U3d)(  #218 (line in Coconut source)
    execParser(info((_coconut_op_U3c_U2a_U2a_U3e)(arguments, helper), progDesc("A queue of tasks in PostgreSQL"))),  #219 (line in Coconut source)
    ident))  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)


if __name__ == "__main__":  #224 (line in Coconut source)
    unsafePerformIO(main)  #225 (line in Coconut source)

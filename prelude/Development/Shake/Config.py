#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x781af3bd

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Development/Shake/Config.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Config: settings for a build in a file, such as

    # what to compile with
    HEADERS_DIR = /path/to/dir
    CFLAGS = -O2 -I${HEADERS_DIR} -g
    include more.cfg

which are what build.ninja's variables look like. Changing one of them only
runs the rules that use it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



import re as _re  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import seqM  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.base.types import error  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import newCache  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import RuleResult  #20 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.File import need  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Oracle import addOracle  #23 (line in Coconut source)
from prelude.Development.Shake.Internal.Rules.Oracle import askOracle  #23 (line in Coconut source)


# (a dollar before the end of a line goes on to the next one)
_line = _re.compile(r"(?:\$\r?\n *|\$.|[^\r\n$])*")  #27 (line in Coconut source)
_binding = _re.compile(r"([\w.-]+)(?: |\$\r?\n *)*=(?: |\$\r?\n *)*", _re.ASCII)  #28 (line in Coconut source)
_dollar = _re.compile(r"\$(?:([$ :])|\r?\n *|\{([\w.-]+)\}|([\w-]+))", _re.ASCII)  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _expand(env: frozendict[str, str], text: str) -> str:  #32 (line in Coconut source)
    return _coconut_tail_call_of(_dollar.sub)(lambda found: found[1] or env.get(found[2] or found[3] or "", ""), text)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #32 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _define(env: frozendict[str, str], line: str) -> frozendict[str, str]:  #36 (line in Coconut source)
        # (what's indented belongs to a rule or a build statement, which don't matter here)
        if not line.strip() or line[0] in " #":  #39 (line in Coconut source)
            return env  #39 (line in Coconut source)
        _coconut_case_item_0 = line  #40 (line in Coconut source)
        if _coconut.bool():  #40 (line in Coconut source)
            path = _coconut_sentinel  #40 (line in Coconut source)
            return _parse(env, _expand(env, path.lstrip()))  #40 (line in Coconut source)
        if _re.match(r"(?:build|rule|default|pool|subninja) ", line):  #41 (line in Coconut source)
            return env  #41 (line in Coconut source)
        return _bind(env, _binding.match(line), line)  #42 (line in Coconut source)


else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('0 env, line', {"env": 'frozendict[str, str]', "line": 'str', "return": 'frozendict[str, str]'})  #36 (line in Coconut source)
    def _define(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #39 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #39 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_0  #39 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_1  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                env = _coconut_match_set_name_env  #39 (line in Coconut source)
                line = _coconut_match_set_name_line  #39 (line in Coconut source)
                if not line.strip() or line[0] in " #":  #39 (line in Coconut source)

                    return env  #39 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 8) and (_coconut_match_args[1].startswith("include ")):  #40 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_args[0]  #40 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1][8:]  #40 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_2  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                env = _coconut_match_set_name_env  #40 (line in Coconut source)
                path = _coconut_match_set_name_path  #40 (line in Coconut source)

                return _coconut_tail_call_of(_parse)(env, _expand(env, path.lstrip()))  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #41 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #41 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_3  #41 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_4  #41 (line in Coconut source)
                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                    _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                env = _coconut_match_set_name_env  #41 (line in Coconut source)
                line = _coconut_match_set_name_line  #41 (line in Coconut source)
                if _re.match(r"(?:build|rule|default|pool|subninja) ", line):  #41 (line in Coconut source)

                    return env  #41 (line in Coconut source)
                else:  #41 (line in Coconut source)
                    _coconut_match_check_0 = False  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #42 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #42 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_5  #42 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_6  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                env = _coconut_match_set_name_env  #42 (line in Coconut source)
                line = _coconut_match_set_name_line  #42 (line in Coconut source)

                return _coconut_tail_call_of(_bind)(env, _binding.match(line), line)  #42 (line in Coconut source)



        if _coconut_match_check_0 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _define', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def _bind(env: frozendict[str, str], found: T.Any, line: str) -> frozendict[str, str]:  #45 (line in Coconut source)

        if found is None:  #47 (line in Coconut source)
            return error(f"Ninja parse failed when parsing binding, {line}")  #47 (line in Coconut source)
        return env | {found[1]: _expand(env, line[found.end():])}  #48 (line in Coconut source)


else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('0 env, found, line', {"env": 'frozendict[str, str]', "found": 'T.Any', "line": 'str', "return": 'frozendict[str, str]'})  #45 (line in Coconut source)
    def _bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #45 (line in Coconut source)
        if not _coconut_match_check_1:  #47 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                if _coconut_match_args[1] is None:  #47 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #47 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_7  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_1 = True  #47 (line in Coconut source)
            if _coconut_match_check_1:  #47 (line in Coconut source)
                line = _coconut_match_set_name_line  #47 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"Ninja parse failed when parsing binding, {line}")  #47 (line in Coconut source)

        if not _coconut_match_check_1:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("line" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #48 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #48 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("line")  #48 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_8  #48 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_9  #48 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_10  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_1 = True  #48 (line in Coconut source)
            if _coconut_match_check_1:  #48 (line in Coconut source)
                env = _coconut_match_set_name_env  #48 (line in Coconut source)
                found = _coconut_match_set_name_found  #48 (line in Coconut source)
                line = _coconut_match_set_name_line  #48 (line in Coconut source)

                return env | {found[1]: _expand(env, line[found.end():])}  #48 (line in Coconut source)



        if _coconut_match_check_1 is False:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bind', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




def _parse(env: frozendict[str, str], path: str) -> frozendict[str, str]:  #51 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #52 (line in Coconut source)
        return reduce(_define, _line.findall(file.read()), env)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #51 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def readConfigFile(path: str) -> IO[frozendict[str, str]]:  #56 (line in Coconut source)
    """
    readConfigFile :: FilePath -> IO (HashMap String String)
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(readConfigFileWithEnv)([], path)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readConfigFile)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def readConfigFileWithEnv(env: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], path: str) -> IO[frozendict[str, str]]:  #63 (line in Coconut source)
    """
    readConfigFileWithEnv :: [(String, String)] -> FilePath -> IO (HashMap String String)
    -- readConfigFile, with variables that are already defined
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _parse(frozendict(env), path))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readConfigFileWithEnv)  #63 (line in Coconut source)


class ConfigQ(_coconut.NamedTuple("ConfigQ", [("name", 'str')]), RuleResult[Maybe[str]]):  #71 (line in Coconut source)
    """The question of what a setting is."""  #72 (line in Coconut source)


    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('name',)  #71 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        name: str  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #71 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #71 (line in Coconut source)
        __iter_getitem__ = None  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #71 (line in Coconut source)

class ConfigKeysQ(_coconut.collections.namedtuple("ConfigKeysQ", ()), RuleResult[T.List[str]]):  #75 (line in Coconut source)
    """The question of what settings there are."""  #76 (line in Coconut source)


    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #75 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #75 (line in Coconut source)
        __iter_getitem__ = None  #75 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def _using(get: _coconut.typing.Callable[[], Action[frozendict[str, str]]]) -> Rules[Unit]:  #79 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(  #84 (line in Coconut source)
        (seqM)(  #83 (line in Coconut source)
        addOracle(  #80 (line in Coconut source)
            ConfigQ, lambda question: (fmap)(lambda config: _lookup(config, question.name), get())),  #81 (line in Coconut source)
        addOracle(ConfigKeysQ, lambda _: (fmap)(sorted, get()))),  #83 (line in Coconut source)
        pure(()))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_using)  #79 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _lookup(config: frozendict[str, str], name: str) -> Maybe[str]:  #88 (line in Coconut source)
    if name in config:  #89 (line in Coconut source)
        return _coconut_tail_call_of(Just)(config[name])  #89 (line in Coconut source)
    return nothing  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup)  #88 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def usingConfigFile(path: str) -> Rules[Unit]:  #92 (line in Coconut source)
    """
    usingConfigFile :: FilePath -> Rules ()
    -- where getConfig gets settings from
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newCache(lambda _: (seqM)(need([path,]), liftAction(readConfigFile(path)))),  #97 (line in Coconut source)
        (lambda get: _using(lambda: get(()))))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(usingConfigFile)  #92 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def usingConfig(config: T.Mapping[str, str]) -> Rules[Unit]:  #102 (line in Coconut source)
    """
    usingConfig :: HashMap String String -> Rules ()
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_using)(lambda: pure(frozendict(config)))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(usingConfig)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def getConfig(name: str) -> Action[Maybe[str]]:  #109 (line in Coconut source)
    """
    getConfig :: String -> Action (Maybe String)
    -- a setting; the rule runs again if it changes
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(askOracle)(ConfigQ(name))  #114 (line in Coconut source)


#: getConfigKeys :: Action [String]
#: -- the names of all of the settings, sorted
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getConfig)  #109 (line in Coconut source)


getConfigKeys: Action[T.List[str]] = askOracle(ConfigKeysQ())  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


__all__ = [  #122 (line in Coconut source)
    "readConfigFile",  #123 (line in Coconut source)
    "readConfigFileWithEnv",  #124 (line in Coconut source)
    "ConfigQ",  #125 (line in Coconut source)
    "ConfigKeysQ",  #126 (line in Coconut source)
    "usingConfigFile",  #127 (line in Coconut source)
    "usingConfig",  #128 (line in Coconut source)
    "getConfig",  #129 (line in Coconut source)
    "getConfigKeys"]  #130 (line in Coconut source)

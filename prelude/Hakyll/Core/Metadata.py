#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc9f6e675

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Hakyll/Core/Metadata.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Metadata (the hakyll package): what the YAML at the top of a file,
or in the .metadata file beside it, says about it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import ByType  #8 (line in Coconut source)
from prelude.base.classes import fail  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import noInstance  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.Data.Aeson import Array  #12 (line in Coconut source)
from prelude.Data.Aeson import Bool  #12 (line in Coconut source)
from prelude.Data.Aeson import Number  #12 (line in Coconut source)
from prelude.Data.Aeson import String  #12 (line in Coconut source)
from prelude.Data.Aeson import Value  #12 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import DependencyKind  #13 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import DependsOn  #13 (line in Coconut source)
from prelude.Hakyll.Core.Dependencies import PatternDependency  #13 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #18 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #18 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import AnyPattern  #19 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import asPattern  #19 (line in Coconut source)


#: type Metadata = Object
if TYPE_CHECKING:  #23 (line in Coconut source)
    Metadata = _coconut.TypeAliasType("Metadata", 'T.Mapping[str, Value]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Metadata = _coconut_type_alias('Metadata', 'T.Mapping[str, Value]', _coconut.globals())  #23 (line in Coconut source)



if TYPE_CHECKING:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    def _to_string(value: Value) -> Maybe[str]:  #26 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #28 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
        if _coconut.isinstance(value, String):  #28 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(String)(value))[0]  #28 (line in Coconut source)
            return Just(text)  #28 (line in Coconut source)
        if _coconut.isinstance(value, Bool):  #29 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(Bool)(value))[0]  #29 (line in Coconut source)
            return Just("true" if b else "false")  #29 (line in Coconut source)
        if _coconut.isinstance(value, Number):  #30 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Number)(value))[0]  #30 (line in Coconut source)
            return Just(str(int(n)) if n == int(n) else str(n))  #30 (line in Coconut source)
        return Nothing()  #31 (line in Coconut source)


else:  #26 (line in Coconut source)
    @_coconut_tco  #26 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'Value', "return": 'Maybe[str]'})  #26 (line in Coconut source)
    def _to_string(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #26 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
        if not _coconut_match_check_0:  #28 (line in Coconut source)
            if _coconut_match_args_len == 1:  #28 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #28 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #28 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, String, 'String', 1)  # type: _coconut_matched_fields  #28 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #28 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #28 (line in Coconut source)
                        if not _coconut_match_kwargs:  #28 (line in Coconut source)
                            _coconut_match_check_0 = True  #28 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #28 (line in Coconut source)
                        _coconut_match_check_0 = None  #28 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, String, 'String', 1, ())  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                text = _coconut_match_set_name_text  #28 (line in Coconut source)

                return _coconut_tail_call_of(Just)(text)  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #29 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #29 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #29 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_3[0]  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #29 (line in Coconut source)
                        _coconut_match_check_0 = None  #29 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Bool, 'Bool', 1, ())  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                b = _coconut_match_set_name_b  #29 (line in Coconut source)

                return _coconut_tail_call_of(Just)("true" if b else "false")  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number)):  #30 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Number, 'Number', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #30 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_5[0]  #30 (line in Coconut source)
                        if not _coconut_match_kwargs:  #30 (line in Coconut source)
                            _coconut_match_check_0 = True  #30 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #30 (line in Coconut source)
                        _coconut_match_check_0 = None  #30 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Number, 'Number', 1, ())  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                n = _coconut_match_set_name_n  #30 (line in Coconut source)

                return _coconut_tail_call_of(Just)(str(int(n)) if n == int(n) else str(n))  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            if _coconut_match_args_len == 1:  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #31 (line in Coconut source)



        if not _coconut_match_check_0:  #26 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_string', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #26 (line in Coconut source)




@_coconut_tco  #34 (line in Coconut source)
def lookupString(key: str, metadata: Metadata) -> Maybe[str]:  #34 (line in Coconut source)
    """
    lookupString :: String -> Metadata -> Maybe String
    -- a field that's a string, a number, or a boolean
    """  #38 (line in Coconut source)
    if key in metadata:  #39 (line in Coconut source)
        return _coconut_tail_call_of(_to_string)(metadata[key])  #39 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupString)  #34 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def lookupStringList(key: str, metadata: Metadata) -> Maybe[T.List[str]]:  #42 (line in Coconut source)
    """
    lookupStringList :: String -> Metadata -> Maybe [String]
    -- a field that's a list of those
    """  #46 (line in Coconut source)
    values = metadata.get(key)  #47 (line in Coconut source)
    if not ((isinstance)(values, Array)):  #48 (line in Coconut source)
        return _coconut_tail_call_of(Nothing)()  #49 (line in Coconut source)
    texts = [_to_string(value) for value in values.elems]  #50 (line in Coconut source)
    if all(((isinstance)(text, Just) for text in texts)):  #51 (line in Coconut source)
        return _coconut_tail_call_of(Just)([text.x for text in texts if (isinstance)(text, Just)])  #51 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupStringList)  #42 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def _metadata_at(name: str, args: T.Any, example: T.Any) -> T.Any:  #56 (line in Coconut source)
        """A method of MonadMetadata, for the monad of an example."""  #56 (line in Coconut source)

        _coconut_case_args_0 = args  #59 (line in Coconut source)
        _coconut_case_example_0 = example  #59 (line in Coconut source)
        if (defines)(_coconut_case_example_0, name):  #59 (line in Coconut source)
            return method(_coconut_case_example_0, name)(*_coconut_case_args_0)  #59 (line in Coconut source)
        _coconut_case_args_1 = args  #60 (line in Coconut source)
        _coconut_case_example_1 = example  #60 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #64 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(  #65 (line in Coconut source)
                _method(name, *_coconut_case_args_1))  #66 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #68 (line in Coconut source)
        return noInstance("MonadMetadata", _coconut_case_example_2)  #68 (line in Coconut source)


else:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    @_coconut_match_params('0 name, args, example', {"name": 'str', "args": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #56 (line in Coconut source)
    def _metadata_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """A method of MonadMetadata, for the monad of an example."""  #56 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #56 (line in Coconut source)
        if not _coconut_match_check_1:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #59 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #59 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #59 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_6  #59 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_7  #59 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                name = _coconut_match_set_name_name  #59 (line in Coconut source)
                args = _coconut_match_set_name_args  #59 (line in Coconut source)
                example = _coconut_match_set_name_example  #59 (line in Coconut source)
                if (defines)(example, name):  #59 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, name))(*args)  #59 (line in Coconut source)
                else:  #59 (line in Coconut source)
                    _coconut_match_check_1 = False  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #60 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #60 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #60 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_9  #60 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_10  #60 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_11  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                name = _coconut_match_set_name_name  #60 (line in Coconut source)
                args = _coconut_match_set_name_args  #60 (line in Coconut source)
                example = _coconut_match_set_name_example  #60 (line in Coconut source)
                if (defines)(example, "__lift__"):  #64 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #65 (line in Coconut source)
                        _method(name, *args))  #66 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut_match_check_1 = False  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #68 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_12  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                example = _coconut_match_set_name_example  #68 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadMetadata", example)  #68 (line in Coconut source)



        if _coconut_match_check_1 is False:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _metadata_at', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)




@_coconut_tco  #71 (line in Coconut source)
def _method(name: str, *args: T.Any) -> T.Any:  #71 (line in Coconut source)
    return _coconut_tail_call_of(ByType)(  #71 (line in Coconut source)
        name.strip("_"), _coconut_partial(_metadata_at, name, args))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_method)  #71 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def getMetadata(identifier: _coconut.typing.Union[Identifier, str]) -> T.Any:  #76 (line in Coconut source)
    """
    getMetadata :: MonadMetadata m => Identifier -> m Metadata
    -- in a Compiler or in Rules, or a monad with a static __getMetadata__ method
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(_method)("__getMetadata__", asIdentifier(identifier))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMetadata)  #76 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def getMatches(pattern: AnyPattern) -> T.Any:  #84 (line in Coconut source)
    """
    getMatches :: MonadMetadata m => Pattern -> m [Identifier]
    -- (with __getMatches__)
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(_method)("__getMatches__", asPattern(pattern))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMatches)  #84 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def getAllMetadata(pattern: AnyPattern) -> T.Any:  #92 (line in Coconut source)
    """
    getAllMetadata :: MonadMetadata m => Pattern -> m [(Identifier, Metadata)]
    -- (with __getAllMetadata__)
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(_method)("__getAllMetadata__", asPattern(pattern))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAllMetadata)  #92 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def getMetadataField(identifier: _coconut.typing.Union[Identifier, str], key: str) -> T.Any:  #100 (line in Coconut source)
    """
    getMetadataField :: MonadMetadata m => Identifier -> String -> m (Maybe String)
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(lookupString, key), getMetadata(identifier))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMetadataField)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def getMetadataField_(identifier: _coconut.typing.Union[Identifier, str], key: str) -> T.Any:  #107 (line in Coconut source)
    """
    getMetadataField' :: (MonadFail m, MonadMetadata m) => Identifier -> String -> m String
    -- which fails if there isn't one
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(getMetadataField(identifier, key).__bind__)(_coconut_partial(maybe,  #112 (line in Coconut source)
        fail(  #113 (line in Coconut source)
            f"Hakyll.Core.Metadata.getMetadataField': Item {show(asIdentifier(identifier))} "  #114 (line in Coconut source)
            + f"has no metadata field {show(key)}"),  #115 (line in Coconut source)
        pure))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMetadataField_)  #107 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def makePatternDependency(kind: DependencyKind, pattern: AnyPattern) -> T.Any:  #121 (line in Coconut source)
    """
    makePatternDependency :: MonadMetadata m => DependencyKind -> Pattern -> m Dependency
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #125 (line in Coconut source)
        lambda found: DependsOn(  #126 (line in Coconut source)
            kind, PatternDependency(asPattern(pattern), frozenset(found))),  #127 (line in Coconut source)
        getMatches(pattern))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makePatternDependency)  #121 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "Metadata",  #134 (line in Coconut source)
    "lookupString",  #135 (line in Coconut source)
    "lookupStringList",  #136 (line in Coconut source)
    "getMetadata",  #137 (line in Coconut source)
    "getMatches",  #138 (line in Coconut source)
    "getAllMetadata",  #139 (line in Coconut source)
    "getMetadataField",  #140 (line in Coconut source)
    "getMetadataField_",  #141 (line in Coconut source)
    "makePatternDependency"]  #142 (line in Coconut source)

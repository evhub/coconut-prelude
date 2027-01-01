#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7f99c89b

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../../prelude-source/System/Console/CmdArgs/Explicit/SplitJoin.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Explicit.SplitJoin (from the cmdargs package): command
lines as single strings, with the rules for quotes that Windows has.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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


def joinArgs(args: _coconut.typing.Sequence[str]) -> str:  #9 (line in Coconut source)
    """
    joinArgs :: [String] -> String
    """  #12 (line in Coconut source)
    return " ".join(map(_quoted, args))  #13 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinArgs)  #9 (line in Coconut source)


def _quoted(arg: str) -> str:  #16 (line in Coconut source)
    _coconut_where_has_space_0 = any((c.isspace() for c in arg))  #18 (line in Coconut source)
    _coconut_where_quote_0 = '"' if _coconut_where_has_space_0 or arg == "" else ""  #19 (line in Coconut source)
    _coconut_where_doubled_0 = arg.replace('\\"', "\0").replace('"', '\\"').replace("\0", '\\\\\\"')  #20 (line in Coconut source)
    _coconut_where_escaped_0 = _coconut_where_doubled_0 + "\\" if _coconut_where_has_space_0 and arg.endswith("\\") else _coconut_where_doubled_0  #21 (line in Coconut source)


    return _coconut_where_quote_0 + _coconut_where_escaped_0 + _coconut_where_quote_0  #17 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #16 (line in Coconut source)


class _coconut_union__State(_coconut.union_base):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Between], _coconut.typing.Type[_Plain], _coconut.typing.Type[_InQuotes]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__State]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('_Between', '_Plain', '_InQuotes')  #24 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__State = _coconut.class_named(_coconut_py_str('_State'))(_coconut_union__State)  #24 (line in Coconut source)
class _Between(_coconut_union__State, _coconut.collections.namedtuple("_Between", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

class _Plain(_coconut_union__State, _coconut.collections.namedtuple("_Plain", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

class _InQuotes(_coconut_union__State, _coconut.collections.namedtuple("_InQuotes", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)



if TYPE_CHECKING:  #24 (line in Coconut source)
    _State: _coconut.typing.TypeAlias = _Between | _Plain | _InQuotes  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union__State.__union_variants__ = (_Between, _Plain, _InQuotes)  #24 (line in Coconut source)
    _coconut_union__State.__union__ = _coconut_union__State  #24 (line in Coconut source)
    _State = _coconut_union__State  #24 (line in Coconut source)

@_coconut_tco  #30 (line in Coconut source)
def splitArgs(line: str) -> _coconut.typing.Sequence[str]:  #30 (line in Coconut source)
    """
    splitArgs :: String -> [String]
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(_split)(_Between(), line, (), "")  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitArgs)  #30 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def _split(state: _State, line: str, done: T.Tuple[str, ...], arg: str) -> _coconut.typing.Sequence[str]:  #37 (line in Coconut source)

        if _coconut.isinstance(state, _Between) and line == "":  #44 (line in Coconut source)
            return [*done,]  #44 (line in Coconut source)
        if _coconut.isinstance(state, _Between):  #45 (line in Coconut source)
            if line[0].isspace():  #45 (line in Coconut source)
                return _split(_Between(), line[1:], done, arg)  #46 (line in Coconut source)
        # (a quote that's at the end is an argument of its own)
        if _coconut.isinstance(state, _Between):  #48 (line in Coconut source)
            if line in ('"', '""'):  #48 (line in Coconut source)
                return [*done, ""]  #48 (line in Coconut source)
        if _coconut.isinstance(state, _Between):  #49 (line in Coconut source)
            return _split(_Plain(), line, done, "")  #49 (line in Coconut source)
        if line == "":  #50 (line in Coconut source)
            return [*done, arg]  #50 (line in Coconut source)
        _coconut_case_item_0 = line  #51 (line in Coconut source)
        if _coconut.bool():  #51 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_sentinel  #51 (line in Coconut source)
            return _split(state, _coconut_case_rest_0, done, arg + '"')  #51 (line in Coconut source)
        _coconut_case_item_1 = line  #52 (line in Coconut source)
        if _coconut.bool():  #52 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_sentinel  #52 (line in Coconut source)
            return _split(state, _coconut_case_rest_1, done, arg + '"')  #52 (line in Coconut source)
        _coconut_case_item_2 = line  #53 (line in Coconut source)
        if _coconut.bool():  #53 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_sentinel  #53 (line in Coconut source)
            return _split(state, '"' + _coconut_case_rest_2, done, arg + "\\")  #53 (line in Coconut source)
        _coconut_case_item_3 = line  #54 (line in Coconut source)
        if _coconut.isinstance(state, _Plain) and _coconut.bool():  #54 (line in Coconut source)
            _coconut_case_rest_3 = _coconut_sentinel  #54 (line in Coconut source)
            return _split(_InQuotes(), _coconut_case_rest_3, done, arg)  #54 (line in Coconut source)
        _coconut_case_item_4 = line  #55 (line in Coconut source)
        if _coconut.isinstance(state, _InQuotes) and _coconut.bool():  #55 (line in Coconut source)
            _coconut_case_rest_4 = _coconut_sentinel  #55 (line in Coconut source)
            return _split(_Plain(), _coconut_case_rest_4, done, arg + '"')  #55 (line in Coconut source)
        _coconut_case_item_5 = line  #56 (line in Coconut source)
        if _coconut.isinstance(state, _InQuotes) and _coconut.bool():  #56 (line in Coconut source)
            _coconut_case_rest_5 = _coconut_sentinel  #56 (line in Coconut source)
            return _split(_Plain(), _coconut_case_rest_5, done, arg)  #56 (line in Coconut source)
        if _coconut.isinstance(state, _Plain):  #57 (line in Coconut source)
            if line[0].isspace():  #57 (line in Coconut source)
                return _split(_Between(), line[1:], (*done, arg), "")  #58 (line in Coconut source)
        _coconut_case_state_0 = _coconut_sentinel  #59 (line in Coconut source)
        return _split(_coconut_case_state_0, line[1:], done, arg + line[0])  #59 (line in Coconut source)


else:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    @_coconut_match_params('0 state, line, done, arg', {"state": '_State', "line": 'str', "done": 'T.Tuple[str, ...]', "arg": 'str', "return": '_coconut.typing.Sequence[str]'})  #37 (line in Coconut source)
    def _split(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #37 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #37 (line in Coconut source)
        while True:  #37 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #37 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("done" not in _coconut_match_kwargs):  #44 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #44 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[2]  #44 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_0, _Between):  #44 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Between and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, _Between, '_Between', 0)  #44 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                    _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    done = _coconut_match_set_name_done  #44 (line in Coconut source)

                    return [*done,]  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("arg" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #45 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #45 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #45 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("arg")  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, _Between):  #45 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Between and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, _Between, '_Between', 0)  #45 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_3  #45 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_4  #45 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_5  #45 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    line = _coconut_match_set_name_line  #45 (line in Coconut source)
                    done = _coconut_match_set_name_done  #45 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #45 (line in Coconut source)
                    if line[0].isspace():  #45 (line in Coconut source)

                        try:  #46 (line in Coconut source)
                            _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #46 (line in Coconut source)
                        except _coconut.NameError:  #46 (line in Coconut source)
                            _coconut_tre_check_0 = False  #46 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #46 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_Between(), line[1:], done, arg)  #46 (line in Coconut source)
                            continue  #46 (line in Coconut source)
                        else:  #46 (line in Coconut source)
                            return _coconut_tail_call_of(_split)(_Between(), line[1:], done, arg)  #46 (line in Coconut source)


                    else:  #45 (line in Coconut source)
                        _coconut_match_check_0 = False  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("line" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #48 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #48 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_args[1]  #48 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[2]  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, _Between):  #48 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is _Between and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, _Between, '_Between', 0)  #48 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    line = _coconut_match_set_name_line  #48 (line in Coconut source)
                    done = _coconut_match_set_name_done  #48 (line in Coconut source)
                    if line in ('"', '""'):  #48 (line in Coconut source)

                        return [*done, ""]  #48 (line in Coconut source)
                    else:  #48 (line in Coconut source)
                        _coconut_match_check_0 = False  #48 (line in Coconut source)

            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("line" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #49 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_args[1]  #49 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[2]  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, _Between):  #49 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Between and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, _Between, '_Between', 0)  #49 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    line = _coconut_match_set_name_line  #49 (line in Coconut source)
                    done = _coconut_match_set_name_done  #49 (line in Coconut source)

                    try:  #49 (line in Coconut source)
                        _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #49 (line in Coconut source)
                    except _coconut.NameError:  #49 (line in Coconut source)
                        _coconut_tre_check_0 = False  #49 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #49 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_Plain(), line, done, "")  #49 (line in Coconut source)
                        continue  #49 (line in Coconut source)
                    else:  #49 (line in Coconut source)
                        return _coconut_tail_call_of(_split)(_Plain(), line, done, "")  #49 (line in Coconut source)


            if not _coconut_match_check_0:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("arg" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #50 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #50 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("arg")  #50 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_11  #50 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_12  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    done = _coconut_match_set_name_done  #50 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #50 (line in Coconut source)

                    return [*done, arg]  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("arg" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith('"""')):  #51 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_args[0]  #51 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #51 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("arg")  #51 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[1][3:]  #51 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_13  #51 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_14  #51 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_15  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    state = _coconut_match_set_name_state  #51 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #51 (line in Coconut source)
                    done = _coconut_match_set_name_done  #51 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #51 (line in Coconut source)

                    try:  #51 (line in Coconut source)
                        _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #51 (line in Coconut source)
                    except _coconut.NameError:  #51 (line in Coconut source)
                        _coconut_tre_check_0 = False  #51 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #51 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(state, rest, done, arg + '"')  #51 (line in Coconut source)
                        continue  #51 (line in Coconut source)
                    else:  #51 (line in Coconut source)
                        return _coconut_tail_call_of(_split)(state, rest, done, arg + '"')  #51 (line in Coconut source)


            if not _coconut_match_check_0:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("arg" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith('\\"')):  #52 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_args[0]  #52 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #52 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("arg")  #52 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[1][2:]  #52 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_16  #52 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_17  #52 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    state = _coconut_match_set_name_state  #52 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #52 (line in Coconut source)
                    done = _coconut_match_set_name_done  #52 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #52 (line in Coconut source)

                    try:  #52 (line in Coconut source)
                        _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #52 (line in Coconut source)
                    except _coconut.NameError:  #52 (line in Coconut source)
                        _coconut_tre_check_0 = False  #52 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #52 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(state, rest, done, arg + '"')  #52 (line in Coconut source)
                        continue  #52 (line in Coconut source)
                    else:  #52 (line in Coconut source)
                        return _coconut_tail_call_of(_split)(state, rest, done, arg + '"')  #52 (line in Coconut source)


            if not _coconut_match_check_0:  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("state" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("arg" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 3) and (_coconut_match_args[1].startswith('\\\\"')):  #53 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_args[0]  #53 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #53 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("arg")  #53 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[1][3:]  #53 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_19  #53 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_20  #53 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_21  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    state = _coconut_match_set_name_state  #53 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #53 (line in Coconut source)
                    done = _coconut_match_set_name_done  #53 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #53 (line in Coconut source)

                    try:  #53 (line in Coconut source)
                        _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #53 (line in Coconut source)
                    except _coconut.NameError:  #53 (line in Coconut source)
                        _coconut_tre_check_0 = False  #53 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #53 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(state, '"' + rest, done, arg + "\\")  #53 (line in Coconut source)
                        continue  #53 (line in Coconut source)
                    else:  #53 (line in Coconut source)
                        return _coconut_tail_call_of(_split)(state, '"' + rest, done, arg + "\\")  #53 (line in Coconut source)


            if not _coconut_match_check_0:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("arg" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #54 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0]  #54 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #54 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("arg")  #54 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, _Plain):  #54 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Plain and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, _Plain, '_Plain', 0)  #54 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_args[1][1:]  #54 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_23  #54 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_24  #54 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #54 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_26  #54 (line in Coconut source)
                                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                    _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #54 (line in Coconut source)
                    done = _coconut_match_set_name_done  #54 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #54 (line in Coconut source)

                    try:  #54 (line in Coconut source)
                        _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #54 (line in Coconut source)
                    except _coconut.NameError:  #54 (line in Coconut source)
                        _coconut_tre_check_0 = False  #54 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #54 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_InQuotes(), rest, done, arg)  #54 (line in Coconut source)
                        continue  #54 (line in Coconut source)
                    else:  #54 (line in Coconut source)
                        return _coconut_tail_call_of(_split)(_InQuotes(), rest, done, arg)  #54 (line in Coconut source)


            if not _coconut_match_check_0:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("arg" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith('""')):  #55 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[0]  #55 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #55 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("arg")  #55 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_27, _InQuotes):  #55 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _InQuotes and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, _InQuotes, '_InQuotes', 0)  #55 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_args[1][2:]  #55 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_28  #55 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_29  #55 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #55 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_31  #55 (line in Coconut source)
                                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                    _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #55 (line in Coconut source)
                    done = _coconut_match_set_name_done  #55 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #55 (line in Coconut source)

                    try:  #55 (line in Coconut source)
                        _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #55 (line in Coconut source)
                    except _coconut.NameError:  #55 (line in Coconut source)
                        _coconut_tre_check_0 = False  #55 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #55 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_Plain(), rest, done, arg + '"')  #55 (line in Coconut source)
                        continue  #55 (line in Coconut source)
                    else:  #55 (line in Coconut source)
                        return _coconut_tail_call_of(_split)(_Plain(), rest, done, arg + '"')  #55 (line in Coconut source)


            if not _coconut_match_check_0:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("arg" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #56 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[0]  #56 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #56 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("arg")  #56 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_32, _InQuotes):  #56 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _InQuotes and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, _InQuotes, '_InQuotes', 0)  #56 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_args[1][1:]  #56 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_33  #56 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_34  #56 (line in Coconut source)
                            if _coconut_match_temp_35 is not None:  #56 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_36  #56 (line in Coconut source)
                                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                    _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #56 (line in Coconut source)
                    done = _coconut_match_set_name_done  #56 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #56 (line in Coconut source)

                    try:  #56 (line in Coconut source)
                        _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #56 (line in Coconut source)
                    except _coconut.NameError:  #56 (line in Coconut source)
                        _coconut_tre_check_0 = False  #56 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #56 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_Plain(), rest, done, arg)  #56 (line in Coconut source)
                        continue  #56 (line in Coconut source)
                    else:  #56 (line in Coconut source)
                        return _coconut_tail_call_of(_split)(_Plain(), rest, done, arg)  #56 (line in Coconut source)


            if not _coconut_match_check_0:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("arg" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #57 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #57 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("arg")  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, _Plain):  #57 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is _Plain and _coconut.len(_coconut_match_temp_37) == 0 else _coconut_match_data_fields(_coconut_match_temp_37, _Plain, '_Plain', 0)  #57 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_38  #57 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_39  #57 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_40  #57 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    line = _coconut_match_set_name_line  #57 (line in Coconut source)
                    done = _coconut_match_set_name_done  #57 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #57 (line in Coconut source)
                    if line[0].isspace():  #57 (line in Coconut source)

                        try:  #58 (line in Coconut source)
                            _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #58 (line in Coconut source)
                        except _coconut.NameError:  #58 (line in Coconut source)
                            _coconut_tre_check_0 = False  #58 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #58 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_Between(), line[1:], (*done, arg), "")  #58 (line in Coconut source)
                            continue  #58 (line in Coconut source)
                        else:  #58 (line in Coconut source)
                            return _coconut_tail_call_of(_split)(_Between(), line[1:], (*done, arg), "")  #58 (line in Coconut source)

                    else:  #57 (line in Coconut source)
                        _coconut_match_check_0 = False  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #59 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("arg" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #59 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("line")  #59 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #59 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("arg")  #59 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_42  #59 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_43  #59 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_44  #59 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_45  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    state = _coconut_match_set_name_state  #59 (line in Coconut source)
                    line = _coconut_match_set_name_line  #59 (line in Coconut source)
                    done = _coconut_match_set_name_done  #59 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #59 (line in Coconut source)

                    try:  #59 (line in Coconut source)
                        _coconut_tre_check_0 = _split is _coconut_recursive_func_0  #59 (line in Coconut source)
                    except _coconut.NameError:  #59 (line in Coconut source)
                        _coconut_tre_check_0 = False  #59 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #59 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(state, line[1:], done, arg + line[0])  #59 (line in Coconut source)
                        continue  #59 (line in Coconut source)
                    else:  #59 (line in Coconut source)
                        return _coconut_tail_call_of(_split)(state, line[1:], done, arg + line[0])  #59 (line in Coconut source)




            if _coconut_match_check_0 is False:  #37 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _split', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)
            return None  #37 (line in Coconut source)

    _coconut_recursive_func_0 = _split  #37 (line in Coconut source)



__all__ = [  #62 (line in Coconut source)
    "joinArgs",  #63 (line in Coconut source)
    "splitArgs"]  #64 (line in Coconut source)

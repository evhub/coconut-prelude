#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14643e6e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/System/Console/CmdArgs/Explicit/Complete.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Explicit.Complete (from the cmdargs package): what a
word on a command line can be completed to, and the shell's side of it.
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

from prelude.base.deriving import Eq  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.List import nub  #10 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #11 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Process import argsPick  #12 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Arg  #13 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Flag  #13 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagInfo  #13 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagNone  #13 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagOpt  #13 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagOptRare  #13 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import FlagReq  #13 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Mode  #13 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagNone  #13 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeFlags  #13 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import modeModes  #13 (line in Coconut source)


@deriving(Eq, Ord)  #28 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Complete'))  #29 (line in Coconut source)
class _coconut_union_Complete(_coconut.union_base):  #29 (line in Coconut source)
    """
    data Complete
        = CompleteValue String         -- to a particular value
        | CompleteFile String FilePath -- to a prefix, and a file
        | CompleteDir String FilePath  -- to a prefix, and a directory
    """  #35 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CompleteValue], _coconut.typing.Type[CompleteFile], _coconut.typing.Type[CompleteDir]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Complete]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('CompleteValue', 'CompleteFile', 'CompleteDir')  #29 (line in Coconut source)

    if TYPE_CHECKING:  #42 (line in Coconut source)
        def __show__(self: Complete) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #42 (line in Coconut source)
                if _coconut.isinstance(self, CompleteValue) or _coconut.isinstance(self, CompleteFile) or _coconut.isinstance(self, CompleteDir):  #42 (line in Coconut source)
                    pass  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #42 (line in Coconut source)
            if _coconut.isinstance(self, CompleteValue):  #44 (line in Coconut source)
                value = self.value  #44 (line in Coconut source)
                return f"VALUE {value}"  #44 (line in Coconut source)
            if _coconut.isinstance(self, CompleteFile):  #45 (line in Coconut source)
                _coconut_case_before_0 = self.before  #45 (line in Coconut source)
                _coconut_case_path_0 = self.path  #45 (line in Coconut source)
                return f"FILE {_coconut_case_before_0} {_coconut_case_path_0}"  #45 (line in Coconut source)
            if _coconut.isinstance(self, CompleteDir):  #46 (line in Coconut source)
                _coconut_case_before_1 = self.before  #46 (line in Coconut source)
                _coconut_case_path_1 = self.path  #46 (line in Coconut source)
                return f"DIR {_coconut_case_before_1} {_coconut_case_path_1}"  #46 (line in Coconut source)


            raise _coconut.NotImplementedError  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #42 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, CompleteValue):  #44 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, CompleteValue, 'CompleteValue', 1)  #44 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    value = _coconut_match_set_name_value  #44 (line in Coconut source)

                    return f"VALUE {value}"  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, CompleteFile):  #45 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, CompleteFile, 'CompleteFile', 2)  #45 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_3[0]  #45 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_3[1]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    before = _coconut_match_set_name_before  #45 (line in Coconut source)
                    path = _coconut_match_set_name_path  #45 (line in Coconut source)

                    return f"FILE {before} {path}"  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                if _coconut_match_args_len == 1:  #46 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, CompleteDir):  #46 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, CompleteDir, 'CompleteDir', 2)  #46 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #46 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_5[0]  #46 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_5[1]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    before = _coconut_match_set_name_before  #46 (line in Coconut source)
                    path = _coconut_match_set_name_path  #46 (line in Coconut source)

                    return f"DIR {before} {path}"  #46 (line in Coconut source)



            if _coconut_match_check_0 is False:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)
class CompleteValue(_coconut_union_Complete, _coconut.NamedTuple("CompleteValue", [("value", 'str')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('value',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        value: str  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #37 (line in Coconut source)
class CompleteFile(_coconut_union_Complete, _coconut.NamedTuple("CompleteFile", [("before", 'str'), ("path", 'str')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('before', 'path')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        before: str  #38 (line in Coconut source)
        path: str  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, path,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'path'))  #38 (line in Coconut source)
class CompleteDir(_coconut_union_Complete, _coconut.NamedTuple("CompleteDir", [("before", 'str'), ("path", 'str')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('before', 'path')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        before: str  #39 (line in Coconut source)
        path: str  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, path,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'path'))  #39 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    Complete: _coconut.typing.TypeAlias = CompleteValue | CompleteFile | CompleteDir  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_Complete.__union_variants__ = (CompleteValue, CompleteFile, CompleteDir)  #29 (line in Coconut source)
    _coconut_union_Complete.__union__ = _coconut_union_Complete  #29 (line in Coconut source)
    Complete = _coconut_union_Complete  #29 (line in Coconut source)

if TYPE_CHECKING:  #49 (line in Coconut source)
    def _prepend(before: str, completion: Complete) -> Complete:  #49 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #49 (line in Coconut source)
            if _coconut.isinstance(completion, CompleteValue) or _coconut.isinstance(completion, CompleteFile) or _coconut.isinstance(completion, CompleteDir):  #49 (line in Coconut source)
                pass  #49 (line in Coconut source)
            else:  #49 (line in Coconut source)
                _coconut.match_must_be_total(completion)  #49 (line in Coconut source)
        if _coconut.isinstance(completion, CompleteValue):  #51 (line in Coconut source)
            value = completion.value  #51 (line in Coconut source)
            _coconut_case_more_0 = before  #51 (line in Coconut source)
            return CompleteValue(_coconut_case_more_0 + value)  #51 (line in Coconut source)
        if _coconut.isinstance(completion, CompleteFile):  #52 (line in Coconut source)
            _coconut_case_before_2 = completion.before  #52 (line in Coconut source)
            _coconut_case_path_2 = completion.path  #52 (line in Coconut source)
            _coconut_case_more_1 = before  #52 (line in Coconut source)
            return CompleteFile(_coconut_case_more_1 + _coconut_case_before_2, _coconut_case_path_2)  #52 (line in Coconut source)
        if _coconut.isinstance(completion, CompleteDir):  #53 (line in Coconut source)
            _coconut_case_before_3 = completion.before  #53 (line in Coconut source)
            _coconut_case_path_3 = completion.path  #53 (line in Coconut source)
            _coconut_case_more_2 = before  #53 (line in Coconut source)
            return CompleteDir(_coconut_case_more_2 + _coconut_case_before_3, _coconut_case_path_3)  #53 (line in Coconut source)


        raise _coconut.NotImplementedError  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    @_coconut_match_params('2 before, completion', {"before": 'str', "completion": 'Complete', "return": 'Complete'})  #49 (line in Coconut source)
    def _prepend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        if not _coconut_match_check_1:  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("more" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_match_args[0]  #51 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, CompleteValue):  #51 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, CompleteValue, 'CompleteValue', 1)  #51 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_7[0]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                more = _coconut_match_set_name_more  #51 (line in Coconut source)
                value = _coconut_match_set_name_value  #51 (line in Coconut source)

                return CompleteValue(more + value)  #51 (line in Coconut source)

        if not _coconut_match_check_1:  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("more" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, CompleteFile):  #52 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, CompleteFile, 'CompleteFile', 2)  #52 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_9[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_9[1]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                more = _coconut_match_set_name_more  #52 (line in Coconut source)
                before = _coconut_match_set_name_before  #52 (line in Coconut source)
                path = _coconut_match_set_name_path  #52 (line in Coconut source)

                return CompleteFile(more + before, path)  #52 (line in Coconut source)

        if not _coconut_match_check_1:  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("more" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_match_args[0]  #53 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, CompleteDir):  #53 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, CompleteDir, 'CompleteDir', 2)  #53 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_11[0]  #53 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_11[1]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                more = _coconut_match_set_name_more  #53 (line in Coconut source)
                before = _coconut_match_set_name_before  #53 (line in Coconut source)
                path = _coconut_match_set_name_path  #53 (line in Coconut source)

                return CompleteDir(more + before, path)  #53 (line in Coconut source)



        if _coconut_match_check_1 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prepend', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




def complete(mode: Mode[T.Any], args: _coconut.typing.Sequence[str], position: (_coconut.typing.Tuple[int, int])) -> _coconut.typing.Sequence[Complete]:  #56 (line in Coconut source)
    """
    complete :: Mode a -> [String] -> (Int, Int) -> [Complete]
    -- given what's been typed, and the index of the argument that's being
    --  completed (from 0), and the position in it
    """  #61 (line in Coconut source)
    index, _ = position  #62 (line in Coconut source)
    seen, following = args[:index], args[index:]  #63 (line in Coconut source)
    inner, rest = _follow_modes(mode, seen)  #64 (line in Coconut source)
    return [*nub(_follow_args(inner, rest)(following[0] if following else "")),]  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complete)  #56 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _follow_modes(mode: Mode[T.Any], args: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[Mode[T.Any], _coconut.typing.Sequence[str]]):  #68 (line in Coconut source)
    while True:  #68 (line in Coconut source)
        _coconut_case_match_to_0 = _pick_by(((lambda _coconut_obj: _coconut_obj.modeNames) if TYPE_CHECKING else _coconut.operator.attrgetter("modeNames")), args[0], modeModes(mode)) if args else nothing  #69 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        if TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #70 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #70 (line in Coconut source)
            inner = _coconut.unmatched  #70 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #70 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #70 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_12[0]  #70 (line in Coconut source)
                _coconut_case_match_check_0 = True  #70 (line in Coconut source)
        if _coconut_case_match_check_0:  #70 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #70 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #70 (line in Coconut source)
            try:  #70 (line in Coconut source)
                _coconut_tre_check_0 = _follow_modes is _coconut_recursive_func_0  #70 (line in Coconut source)
            except _coconut.NameError:  #70 (line in Coconut source)
                _coconut_tre_check_0 = False  #70 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #70 (line in Coconut source)
                (mode, args,) = (inner, args[1:],)  #70 (line in Coconut source)
                continue  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                return _coconut_tail_call_of(_follow_modes)(inner, args[1:])  #70 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #71 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #71 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #71 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #71 (line in Coconut source)
                return (mode, args)  #71 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #69 (line in Coconut source)
                    _coconut.match_already_handled()  #69 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #69 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #69 (line in Coconut source)

        raise _coconut_MatchError('match _pick_by(.modeNames, args[0], modeModes(mode)) if args else nothing:', _coconut_case_match_to_0)  #69 (line in Coconut source)
        return None  #68 (line in Coconut source)

_coconut_recursive_func_0 = _follow_modes  #68 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_follow_modes)  #68 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def _pick_by(names: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut.typing.Sequence[str]], name: str, xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> Maybe[_coconut_typevar_A_0]:  #74 (line in Coconut source)
    """What has a name, or else what has one that starts with it."""  #75 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)([  #76 (line in Coconut source)
        *(x for x in xs if name in names(x)),  #77 (line in Coconut source)
        *(x for x in xs if any((other.startswith(name) for other in names(x))))])  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pick_by)  #74 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _follow_args(mode: Mode[T.Any], args: _coconut.typing.Sequence[str]) -> _coconut.typing.Callable[[str], _coconut.typing.Sequence[Complete]]:  #82 (line in Coconut source)
    flags = modeFlags(mode)  #83 (line in Coconut source)

    def named(name: str) -> FlagInfo:  #85 (line in Coconut source)
        # (one that doesn't exist takes no value)
        return flag_named(name).flagInfo  #87 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(named, None, lambda: {"str": lambda: str, "FlagInfo": lambda: FlagInfo})  #85 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def flag_named(name: str) -> Flag[T.Any]:  #89 (line in Coconut source)
        return _coconut_tail_call_of(fromMaybe)(flagNone([], ident, ""), _pick_by(((lambda _coconut_obj: _coconut_obj.flagNames) if TYPE_CHECKING else _coconut.operator.attrgetter("flagNames")), name, flags))  #90 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(flag_named, None, lambda: {"str": lambda: str, "Flag": lambda: Flag, "T": lambda: T})  #89 (line in Coconut source)


    if TYPE_CHECKING:  #92 (line in Coconut source)
        @_coconut_tco  #92 (line in Coconut source)
        def follow(i: int, args: _coconut.typing.Sequence[str]) -> _coconut.typing.Callable[[str], _coconut.typing.Sequence[Complete]]:  #92 (line in Coconut source)

            _coconut.must_not_be_text(_coconut.matched_text((args,)))  #94 (line in Coconut source)
            if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0:  #94 (line in Coconut source)
                return _coconut_partial(_expect_arg_or_flag, argsPick(mode, i), flags)  #94 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((args,)))  #95 (line in Coconut source)
            _coconut_case_item_0 = args  #95 (line in Coconut source)
            if _coconut.bool():  #95 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #95 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_0) >= 1  #95 (line in Coconut source)
                _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
                assert _coconut_case_item_1 == "--"  #95 (line in Coconut source)
                _coconut_case_rest_0 = _coconut.list(_coconut_case_item_0)[1:]  #95 (line in Coconut source)
                return _coconut_partial(_expect_arg, argsPick(mode, i + len(_coconut_case_rest_0)))  #95 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((args,)))  #96 (line in Coconut source)
            _coconut_case_item_2 = args  #96 (line in Coconut source)
            if _coconut.bool():  #96 (line in Coconut source)
                _coconut_case_text_0 = _coconut_sentinel  #96 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #96 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_2) >= 1  #96 (line in Coconut source)
                _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)
                _coconut_case_rest_1 = _coconut.list(_coconut_case_item_2)[1:]  #97 (line in Coconut source)
                return (value(i, flag_named(_coconut_case_text_0), _coconut_case_rest_1)  #97 (line in Coconut source)
                    if "=" not in _coconut_case_text_0 and named(_coconut_case_text_0) == FlagReq()  #98 (line in Coconut source)
                    else follow(i, _coconut_case_rest_1))  #99 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((args,)))  #101 (line in Coconut source)
            _coconut_case_item_4 = args  #101 (line in Coconut source)
            if _coconut.bool():  #101 (line in Coconut source)
                _coconut_case_text_1 = _coconut_sentinel  #101 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #101 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_4) >= 1  #101 (line in Coconut source)
                _coconut_case_item_5 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #101 (line in Coconut source)
                _coconut_case_rest_2 = _coconut.list(_coconut_case_item_4)[1:]  #101 (line in Coconut source)
                if _coconut_case_text_1:  #101 (line in Coconut source)
                    return short(i, flag_named(_coconut_case_text_1[0]), _coconut_case_text_1[1:], _coconut_case_rest_2)  #102 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((args,)))  #103 (line in Coconut source)
            _coconut_case_item_6 = args  #103 (line in Coconut source)
            if _coconut.bool():  #103 (line in Coconut source)
                _coconut_case_rest_3 = _coconut_sentinel  #103 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #103 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_6) >= 1  #103 (line in Coconut source)
                return follow(i + 1, _coconut_case_rest_3)  #103 (line in Coconut source)

            raise _coconut.NotImplementedError  #92 (line in Coconut source)
    else:  #92 (line in Coconut source)
        @_coconut_tco  #92 (line in Coconut source)
        @_coconut_match_params('2 i, args', {"i": 'int', "args": '_coconut.typing.Sequence[str]', "return": '_coconut.typing.Callable[[str], _coconut.typing.Sequence[Complete]]'}, closure={"int": lambda: int, "_coconut": lambda: _coconut, "str": lambda: str, "Complete": lambda: Complete})  #92 (line in Coconut source)
        def follow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)

            while True:  #92 (line in Coconut source)
                _coconut_match_check_2 = False  # type: _coconut.bool  #92 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

                _coconut_match_iterators_0 = _coconut_match_iterators()  #92 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
                if not _coconut_match_check_2:  #94 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_args[0]  #94 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[1]  #94 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 0):  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_2 = True  #94 (line in Coconut source)
                    if _coconut_match_check_2:  #94 (line in Coconut source)
                        i = _coconut_match_set_name_i  #94 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #94 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #94 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #94 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(i, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)

                        return _coconut_partial(_expect_arg_or_flag, argsPick(mode, i), flags)  #94 (line in Coconut source)

                if not _coconut_match_check_2:  #95 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #95 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_args[0]  #95 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #95 (line in Coconut source)
                            if (_coconut.len(_coconut_match_temp_15) >= 1) and (_coconut_match_temp_15[0] == "--"):  #95 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_temp_15[1:]  #95 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_16  #95 (line in Coconut source)
                                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                    _coconut_match_check_2 = True  #95 (line in Coconut source)
                    if _coconut_match_check_2:  #95 (line in Coconut source)
                        i = _coconut_match_set_name_i  #95 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #95 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #95 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #95 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #95 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(i, ["--", *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)

                        return _coconut_partial(_expect_arg, argsPick(mode, i + len(rest)))  #95 (line in Coconut source)

                if not _coconut_match_check_2:  #96 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #96 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_args[0]  #96 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #96 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_17) >= 1:  #96 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_temp_17[0]  #96 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_18, _coconut.str)) and (_coconut.len(_coconut_match_temp_18) >= 2) and (_coconut_match_temp_18.startswith("--")):  #96 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut_match_temp_17[1:]  #96 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut_match_temp_18[2:]  #96 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_19  #96 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_20  #96 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                        _coconut_match_check_2 = True  #96 (line in Coconut source)
                    if _coconut_match_check_2:  #96 (line in Coconut source)
                        i = _coconut_match_set_name_i  #96 (line in Coconut source)
                        text = _coconut_match_set_name_text  #96 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #96 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #96 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #96 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #96 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(i, ["--" + text, *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)

                        if "=" not in text and named(text) == FlagReq():  #98 (line in Coconut source)
                            return _coconut_tail_call_of(value)(i, flag_named(text), rest)  #97 (line in Coconut source)
                        try:  #99 (line in Coconut source)
                            _coconut_tre_check_0 = follow is _coconut_recursive_func_1  #99 (line in Coconut source)
                        except _coconut.NameError:  #99 (line in Coconut source)
                            _coconut_tre_check_0 = False  #99 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #99 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (i, rest,), {}  #96 (line in Coconut source)
                            continue  #96 (line in Coconut source)
                        else:  #99 (line in Coconut source)
                            return _coconut_tail_call_of(follow)(i, rest)  #99 (line in Coconut source)


                if not _coconut_match_check_2:  #101 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #101 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_args[0]  #101 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #101 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_21) >= 1:  #101 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_temp_21[0]  #101 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_22, _coconut.str)) and (_coconut.len(_coconut_match_temp_22) >= 1) and (_coconut_match_temp_22.startswith("-")):  #101 (line in Coconut source)
                                    _coconut_match_temp_23 = _coconut_match_temp_21[1:]  #101 (line in Coconut source)
                                    _coconut_match_temp_24 = _coconut_match_temp_22[1:]  #101 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_23  #101 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_24  #101 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                        _coconut_match_check_2 = True  #101 (line in Coconut source)
                    if _coconut_match_check_2:  #101 (line in Coconut source)
                        i = _coconut_match_set_name_i  #101 (line in Coconut source)
                        text = _coconut_match_set_name_text  #101 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #101 (line in Coconut source)
                        if text:  #101 (line in Coconut source)
                            if _coconut_match_iterators_0 and not TYPE_CHECKING:  #101 (line in Coconut source)
                                _coconut_match_iterators_0.clear()  #101 (line in Coconut source)
                            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #101 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(i, ["-" + text, *rest] if text)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)

                            return _coconut_tail_call_of(short)(i, flag_named(text[0]), text[1:], rest)  #102 (line in Coconut source)
                        else:  #101 (line in Coconut source)
                            _coconut_match_check_2 = False  #101 (line in Coconut source)

                if not _coconut_match_check_2:  #103 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs):  #103 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #103 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_args[0]  #103 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #103 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_25) >= 1:  #103 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_temp_25[1:]  #103 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_26  #103 (line in Coconut source)
                                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                    _coconut_match_check_2 = True  #103 (line in Coconut source)
                    if _coconut_match_check_2:  #103 (line in Coconut source)
                        i = _coconut_match_set_name_i  #103 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #103 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #103 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #103 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #103 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(i, [_, *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)

                        try:  #103 (line in Coconut source)
                            _coconut_tre_check_0 = follow is _coconut_recursive_func_1  #103 (line in Coconut source)
                        except _coconut.NameError:  #103 (line in Coconut source)
                            _coconut_tre_check_0 = False  #103 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #103 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (i + 1, rest,), {}  #103 (line in Coconut source)
                            continue  #103 (line in Coconut source)
                        else:  #103 (line in Coconut source)
                            return _coconut_tail_call_of(follow)(i + 1, rest)  #103 (line in Coconut source)



                if _coconut_match_check_2 is False:  #92 (line in Coconut source)
                    raise _coconut_FunctionMatchError('case def follow', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)
                return None  #92 (line in Coconut source)

        _coconut_recursive_func_1 = follow  #92 (line in Coconut source)



    @_coconut_tco  #105 (line in Coconut source)
    def value(i: int, flag: Flag[T.Any], rest: _coconut.typing.Sequence[str]) -> _coconut.typing.Callable[[str], _coconut.typing.Sequence[Complete]]:  #105 (line in Coconut source)
        if rest:  #106 (line in Coconut source)
            return _coconut_tail_call_of(follow)(i, rest[1:])  #106 (line in Coconut source)
        return _coconut_partial(_expect_value, flag)  #106 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(value, None, lambda: {"int": lambda: int, "Flag": lambda: Flag, "T": lambda: T, "_coconut": lambda: _coconut, "str": lambda: str, "Complete": lambda: Complete})  #105 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def short(i: int, flag: Flag[T.Any], text: str, rest: _coconut.typing.Sequence[str]) -> _coconut.typing.Callable[[str], _coconut.typing.Sequence[Complete]]:  #108 (line in Coconut source)
        _coconut_case_match_to_1 = flag.flagInfo  #109 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #110 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, FlagReq if TYPE_CHECKING or _coconut_type(FlagReq) is _coconut_type else _coconut_checkable(FlagReq)):  #110 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_1, FlagReq, 'FlagReq', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #110 (line in Coconut source)
                _coconut_case_match_check_1 = True  #110 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #110 (line in Coconut source)
            if text:  #110 (line in Coconut source)
                return _coconut_tail_call_of(follow)(i, rest)  #110 (line in Coconut source)
            return _coconut_tail_call_of(value)(i, flag, rest)  #110 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #111 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, FlagOpt if TYPE_CHECKING or _coconut_type(FlagOpt) is _coconut_type else _coconut_checkable(FlagOpt)):  #111 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_1, FlagOpt, 'FlagOpt', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                if _coconut_match_temp_28 is not None:  #111 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #111 (line in Coconut source)
                return _coconut_tail_call_of(follow)(i, rest)  #111 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #112 (line in Coconut source)
            _coconut_case_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_1:  #112 (line in Coconut source)
                _coconut_case_match_check_1 = False  #112 (line in Coconut source)
                if not _coconut_case_match_check_1:  #112 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, FlagOptRare if TYPE_CHECKING or _coconut_type(FlagOptRare) is _coconut_type else _coconut_checkable(FlagOptRare)):  #112 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_1, FlagOptRare, 'FlagOptRare', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #112 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #112 (line in Coconut source)

                if not _coconut_case_match_check_1:  #112 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, FlagNone if TYPE_CHECKING or _coconut_type(FlagNone) is _coconut_type else _coconut_checkable(FlagNone)):  #112 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_1, FlagNone, 'FlagNone', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #112 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #112 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #112 (line in Coconut source)
                return _coconut_tail_call_of(follow)(  #113 (line in Coconut source)
                    i,  #114 (line in Coconut source)
                    rest if text == "" or text.startswith("=") else [f"-{text}", *rest])  #115 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(FlagReq, 0)[0] or FlagReq) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(FlagOpt, 1)[0] or FlagOpt) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(FlagOptRare, 1)[0] or FlagOptRare) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(FlagNone, 0)[0] or FlagNone):  #109 (line in Coconut source)
                    _coconut.match_already_handled()  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #109 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #109 (line in Coconut source)

        raise _coconut_MatchError('match flag.flagInfo:', _coconut_case_match_to_1)  #109 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(short, None, lambda: {"int": lambda: int, "Flag": lambda: Flag, "T": lambda: T, "str": lambda: str, "_coconut": lambda: _coconut, "Complete": lambda: Complete})  #108 (line in Coconut source)


    if not args:  #118 (line in Coconut source)
        return lambda word: [  #119 (line in Coconut source)
            *([] if word.startswith("-") else _expect_strings(  #120 (line in Coconut source)
                [m.modeNames for m in modeModes(mode)], word)),  #121 (line in Coconut source)
            *_expect_arg_or_flag(argsPick(mode, 0), flags, word)]  #123 (line in Coconut source)
    return _coconut_tail_call_of(follow)(0, args)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_follow_args)  #82 (line in Coconut source)


def _expect_arg_or_flag(  #128 (line in Coconut source)
    arg: Maybe[Arg[T.Any]],  #129 (line in Coconut source)
    flags: _coconut.typing.Sequence[Flag[T.Any]],  #130 (line in Coconut source)
    word: str) -> _coconut.typing.Sequence[Complete]:  #131 (line in Coconut source)
    return [  #133 (line in Coconut source)
        *_expect_flag(flags, word),  #134 (line in Coconut source)
        *([CompleteValue("-"),] if word == "-" and arg else [])  #135 (line in Coconut source)
        ] if word.startswith("-") else [*_expect_arg(arg, word), *_expect_flag(flags, word)]  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect_arg_or_flag)  #128 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _expect_arg(arg: Maybe[Arg[T.Any]], word: str) -> _coconut.typing.Sequence[Complete]:  #139 (line in Coconut source)
    _coconut_case_match_to_2 = arg  #140 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #141 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #141 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #141 (line in Coconut source)
        _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        if _coconut_match_temp_31 is not None:  #141 (line in Coconut source)
            _coconut_case_match_check_2 = True  #141 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #141 (line in Coconut source)
        return []  #141 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #142 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #142 (line in Coconut source)
            found = _coconut.unmatched  #142 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #142 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #142 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_32[0]  #142 (line in Coconut source)
                _coconut_case_match_check_2 = True  #142 (line in Coconut source)
        if _coconut_case_match_check_2:  #142 (line in Coconut source)
            found = _coconut_match_set_name_found  #142 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #142 (line in Coconut source)
            return _coconut_tail_call_of(_expect_kind)(found.argType, word)  #142 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #140 (line in Coconut source)
        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #140 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #140 (line in Coconut source)
                _coconut.match_already_handled()  #140 (line in Coconut source)
            else:  #140 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #140 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #140 (line in Coconut source)

    raise _coconut_MatchError('match arg:', _coconut_case_match_to_2)  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect_arg)  #139 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _expect_flag(flags: _coconut.typing.Sequence[Flag[T.Any]], word: str) -> _coconut.typing.Sequence[Complete]:  #145 (line in Coconut source)
    def dashed(flag: Flag[T.Any]) -> _coconut.typing.Sequence[str]:  #146 (line in Coconut source)
        return [("--" if len(name) > 1 else "-") + name for name in flag.flagNames]  #147 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashed, None, lambda: {"Flag": lambda: Flag, "T": lambda: T, "_coconut": lambda: _coconut, "str": lambda: str})  #146 (line in Coconut source)


    name, equals, value = word.partition("=")  #149 (line in Coconut source)
    if not equals:  #150 (line in Coconut source)
        return _coconut_tail_call_of(_expect_strings)([*map(dashed, flags),], word)  #151 (line in Coconut source)
    _coconut_case_match_to_3 = _pick_by(dashed, name, flags)  #152 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #153 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #153 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #153 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #153 (line in Coconut source)
            _coconut_case_match_check_3 = True  #153 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #153 (line in Coconut source)
        return []  #154 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #155 (line in Coconut source)
            _coconut_match_set_name_flag = _coconut.unmatched  #155 (line in Coconut source)
            flag = _coconut.unmatched  #155 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #155 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #155 (line in Coconut source)
                _coconut_match_set_name_flag = _coconut_match_temp_34[0]  #155 (line in Coconut source)
                _coconut_case_match_check_3 = True  #155 (line in Coconut source)
        if _coconut_case_match_check_3:  #155 (line in Coconut source)
            flag = _coconut_match_set_name_flag  #155 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #155 (line in Coconut source)
            return [_prepend(f"{name}=", found) for found in _expect_value(flag, value)]  #156 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #152 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #152 (line in Coconut source)
                _coconut.match_already_handled()  #152 (line in Coconut source)
            else:  #152 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #152 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect_flag)  #145 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _expect_value(flag: Flag[T.Any], word: str) -> _coconut.typing.Sequence[Complete]:  #159 (line in Coconut source)
    return _coconut_tail_call_of(_expect_kind)(flag.flagType, word)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect_value)  #159 (line in Coconut source)


def _expect_strings(choices: _coconut.typing.Sequence[_coconut.typing.Sequence[str]], word: str) -> _coconut.typing.Sequence[Complete]:  #163 (line in Coconut source)
    return [  #164 (line in Coconut source)
        CompleteValue(found[0])  #165 (line in Coconut source)
        for names in choices  #166 (line in Coconut source)
        for found in [[name for name in names if name.startswith(word)],]  #167 (line in Coconut source)
        if found]  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect_strings)  #163 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _expect_kind(kind: str, word: str) -> _coconut.typing.Sequence[Complete]:  #172 (line in Coconut source)

        if kind == "FILE":  #174 (line in Coconut source)
            return [CompleteFile("", word),]  #174 (line in Coconut source)
        if kind == "DIR":  #175 (line in Coconut source)
            return [CompleteDir("", word),]  #175 (line in Coconut source)
        if kind == "FILE/DIR":  #176 (line in Coconut source)
            return [CompleteFile("", word), CompleteDir("", word)]  #176 (line in Coconut source)
        if kind == "DIR/FILE":  #177 (line in Coconut source)
            return [CompleteDir("", word), CompleteFile("", word)]  #177 (line in Coconut source)
        _coconut_case_item_7 = kind  #178 (line in Coconut source)
        if _coconut.bool():  #178 (line in Coconut source)
            _coconut_case_kind_0 = _coconut_sentinel  #178 (line in Coconut source)
            return _expect_kind(_coconut_case_kind_0, word)  #178 (line in Coconut source)
        return []  #179 (line in Coconut source)


# (PROG is the program's name. Haskell's always writes to cmdargs.tmp, since
#  $CMDARGS_DEBUG isn't in quotes there)
else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('1 kind, word', {"kind": 'str', "word": 'str', "return": '_coconut.typing.Sequence[Complete]'})  #172 (line in Coconut source)
    def _expect_kind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)

        while True:  #172 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #172 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
            if not _coconut_match_check_3:  #174 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("word" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                    if _coconut_match_args[0] == "FILE":  #174 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("word")  #174 (line in Coconut source)
                        _coconut_match_set_name_word = _coconut_match_temp_35  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_3 = True  #174 (line in Coconut source)
                if _coconut_match_check_3:  #174 (line in Coconut source)
                    word = _coconut_match_set_name_word  #174 (line in Coconut source)

                    return [CompleteFile("", word),]  #174 (line in Coconut source)

            if not _coconut_match_check_3:  #175 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("word" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                    if _coconut_match_args[0] == "DIR":  #175 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("word")  #175 (line in Coconut source)
                        _coconut_match_set_name_word = _coconut_match_temp_36  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_3 = True  #175 (line in Coconut source)
                if _coconut_match_check_3:  #175 (line in Coconut source)
                    word = _coconut_match_set_name_word  #175 (line in Coconut source)

                    return [CompleteDir("", word),]  #175 (line in Coconut source)

            if not _coconut_match_check_3:  #176 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("word" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                    if _coconut_match_args[0] == "FILE/DIR":  #176 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("word")  #176 (line in Coconut source)
                        _coconut_match_set_name_word = _coconut_match_temp_37  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_3 = True  #176 (line in Coconut source)
                if _coconut_match_check_3:  #176 (line in Coconut source)
                    word = _coconut_match_set_name_word  #176 (line in Coconut source)

                    return [CompleteFile("", word), CompleteDir("", word)]  #176 (line in Coconut source)

            if not _coconut_match_check_3:  #177 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("word" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                    if _coconut_match_args[0] == "DIR/FILE":  #177 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("word")  #177 (line in Coconut source)
                        _coconut_match_set_name_word = _coconut_match_temp_38  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_3 = True  #177 (line in Coconut source)
                if _coconut_match_check_3:  #177 (line in Coconut source)
                    word = _coconut_match_set_name_word  #177 (line in Coconut source)

                    return [CompleteDir("", word), CompleteFile("", word)]  #177 (line in Coconut source)

            if not _coconut_match_check_3:  #178 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("word" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("[")) and (_coconut_match_args[0].endswith("]")):  #178 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("word")  #178 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_args[0][1:-1]  #178 (line in Coconut source)
                        _coconut_match_set_name_word = _coconut_match_temp_39  #178 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_40  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_3 = True  #178 (line in Coconut source)
                if _coconut_match_check_3:  #178 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #178 (line in Coconut source)
                    word = _coconut_match_set_name_word  #178 (line in Coconut source)

                    try:  #178 (line in Coconut source)
                        _coconut_tre_check_0 = _expect_kind is _coconut_recursive_func_2  #178 (line in Coconut source)
                    except _coconut.NameError:  #178 (line in Coconut source)
                        _coconut_tre_check_0 = False  #178 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #178 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (kind, word,), {}  #178 (line in Coconut source)
                        continue  #178 (line in Coconut source)
                    else:  #178 (line in Coconut source)
                        return _coconut_tail_call_of(_expect_kind)(kind, word)  #178 (line in Coconut source)


            if not _coconut_match_check_3:  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
                if _coconut_match_args_len == 2:  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_3 = True  #179 (line in Coconut source)
                if _coconut_match_check_3:  #179 (line in Coconut source)

                    return []  #179 (line in Coconut source)





            if _coconut_match_check_3 is False:  #172 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _expect_kind', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)
            return None  #172 (line in Coconut source)

    _coconut_recursive_func_2 = _expect_kind  #172 (line in Coconut source)



_BASH = r"""# Completion for PROG
# Generated by CmdArgs: https://hackage.haskell.org/package/cmdargs
_PROG()
{
    # local CMDARGS_DEBUG=1 # uncomment to debug this script

    COMPREPLY=()
    function add { COMPREPLY[((${#COMPREPLY[@]} + 1))]=$1 ; }
    IFS=$'\n\r'

    export CMDARGS_COMPLETE=$((${COMP_CWORD} - 1))
    result=`PROG ${COMP_WORDS[@]:1}`

    if [ -n "$CMDARGS_DEBUG" ]; then
        echo Call \(${COMP_WORDS[@]:1}, $CMDARGS_COMPLETE\) > cmdargs.tmp
        echo $result >> cmdargs.tmp
    fi
    unset CMDARGS_COMPLETE
    unset CMDARGS_COMPLETE_POS

    for x in $result ; do
        case $x in
            VALUE\ *)
                add ${x:6}
                ;;
            FILE\ *)
                local prefix=`expr match "${x:5}" '\([^ ]*\)'`
                local match=`expr match "${x:5}" '[^ ]* \(.*\)'`
                for x in `compgen -f -- "$match"`; do
                    add $prefix$x
                done
                ;;
            DIR\ *)
                local prefix=`expr match "${x:4}" '\([^ ]*\)'`
                local match=`expr match "${x:4}" '[^ ]* \(.*\)'`
                for x in `compgen -d -- "$match"`; do
                    add $prefix$x
                done
                ;;
        esac
    done
    unset IFS

    if [ -n "$CMDARGS_DEBUG" ]; then
        echo echo COMPREPLY: ${#COMPREPLY[@]} = ${COMPREPLY[@]} >> cmdargs.tmp
    fi
}
complete -o bashdefault -F _PROG PROG"""  #231 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def completeBash(program: str) -> _coconut.typing.Sequence[str]:  #234 (line in Coconut source)
    """
    completeBash :: String -> [String]
    -- a script that completes a program's arguments in bash, by running it
    --  with CMDARGS_COMPLETE
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(_BASH.replace("PROG", program).split)("\n")  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeBash)  #234 (line in Coconut source)


def completeZsh(program: str) -> _coconut.typing.Sequence[str]:  #243 (line in Coconut source)
    """
    completeZsh :: String -> [String]
    -- (as in Haskell, there isn't one yet)
    """  #247 (line in Coconut source)
    return ["echo TODO: help add Zsh completions to cmdargs programs",]  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeZsh)  #243 (line in Coconut source)


__all__ = [  #251 (line in Coconut source)
    "Complete",  #252 (line in Coconut source)
    "CompleteValue",  #253 (line in Coconut source)
    "CompleteFile",  #254 (line in Coconut source)
    "CompleteDir",  #255 (line in Coconut source)
    "complete",  #256 (line in Coconut source)
    "completeBash",  #257 (line in Coconut source)
    "completeZsh"]  #258 (line in Coconut source)

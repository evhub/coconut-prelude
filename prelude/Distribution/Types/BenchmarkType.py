#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8092501

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/BenchmarkType.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.BenchmarkType: how a benchmark is run.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



from prelude.Distribution.Parsec import ParsecParser  #5 (line in Coconut source)
from prelude.Distribution.Parsec import parsecStandard  #5 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #6 (line in Coconut source)
from prelude.Distribution.Types.Version import Version  #7 (line in Coconut source)
from prelude.Distribution.Types.Version import mkVersion  #7 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #8 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #10 (line in Coconut source)


@deriving(Ord, Read)  #13 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('BenchmarkType'))  #14 (line in Coconut source)
class _coconut_union_BenchmarkType(_coconut.union_base):  #14 (line in Coconut source)
    """
    data BenchmarkType = BenchmarkTypeExe Version | BenchmarkTypeUnknown String Version
        deriving (Eq, Ord, Show, Read)
    """  #18 (line in Coconut source)

    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BenchmarkTypeExe], _coconut.typing.Type[BenchmarkTypeUnknown]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BenchmarkType]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('BenchmarkTypeExe', 'BenchmarkTypeUnknown')  #14 (line in Coconut source)

    if TYPE_CHECKING:  #24 (line in Coconut source)
        @_coconut_tco  #24 (line in Coconut source)
        def __pretty__(self: BenchmarkType) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #24 (line in Coconut source)
                if _coconut.isinstance(self, BenchmarkTypeExe) or _coconut.isinstance(self, BenchmarkTypeUnknown):  #24 (line in Coconut source)
                    pass  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #24 (line in Coconut source)
            if _coconut.isinstance(self, BenchmarkTypeExe):  #26 (line in Coconut source)
                _coconut_case_version_0 = self.version  #26 (line in Coconut source)
                return (_coconut_op_U3c_U3e)(text("exitcode-stdio-"), pretty(_coconut_case_version_0))  #26 (line in Coconut source)
            if _coconut.isinstance(self, BenchmarkTypeUnknown):  #27 (line in Coconut source)
                name = self.name  #27 (line in Coconut source)
                _coconut_case_version_1 = self.version  #28 (line in Coconut source)
                return ((_coconut_op_U3c_U3e)(text(f"{name}-"), pretty(_coconut_case_version_1)))  #28 (line in Coconut source)

            raise _coconut.NotImplementedError  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        @_coconut_tco  #24 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Doc'}, classdict=_coconut.locals())  #24 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #26 (line in Coconut source)
                if _coconut_match_args_len == 1:  #26 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, BenchmarkTypeExe):  #26 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, BenchmarkTypeExe, 'BenchmarkTypeExe', 1)  #26 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #26 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_1[0]  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)
                    version = _coconut_match_set_name_version  #26 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("exitcode-stdio-"), pretty(version))  #26 (line in Coconut source)

            if not _coconut_match_check_0:  #27 (line in Coconut source)
                if _coconut_match_args_len == 1:  #27 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, BenchmarkTypeUnknown):  #27 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, BenchmarkTypeUnknown, 'BenchmarkTypeUnknown', 2)  #27 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #27 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_3[0]  #27 (line in Coconut source)
                            _coconut_match_set_name_version = _coconut_match_temp_3[1]  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    name = _coconut_match_set_name_name  #27 (line in Coconut source)
                    version = _coconut_match_set_name_version  #27 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text(f"{name}-"), pretty(version))  #28 (line in Coconut source)


            if _coconut_match_check_0 is False:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




    @staticmethod  #31 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def __parsec__() -> ParsecParser[BenchmarkType]:  #32 (line in Coconut source)
        return _coconut_tail_call_of(parsecStandard)(Version, _named)  #32 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #14 (line in Coconut source)
class BenchmarkTypeExe(_coconut_union_BenchmarkType, _coconut.NamedTuple("BenchmarkTypeExe", [("version", 'Version')]), _coconut.union_variant):  # exitcode-stdio-x.y  #20 (line in Coconut source)
    __slots__ = ()  # exitcode-stdio-x.y  #20 (line in Coconut source)
    _coconut_is_data = True  # exitcode-stdio-x.y  #20 (line in Coconut source)
    __match_args__ = ('version',)  # exitcode-stdio-x.y  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # exitcode-stdio-x.y  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # exitcode-stdio-x.y  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # exitcode-stdio-x.y  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # exitcode-stdio-x.y  #20 (line in Coconut source)
    def __eq__(self, other):  # exitcode-stdio-x.y  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # exitcode-stdio-x.y  #20 (line in Coconut source)
    def __hash__(self):  # exitcode-stdio-x.y  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # exitcode-stdio-x.y  #20 (line in Coconut source)
    if not TYPE_CHECKING:  # exitcode-stdio-x.y  #20 (line in Coconut source)
        version: Version  # exitcode-stdio-x.y  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # exitcode-stdio-x.y  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # exitcode-stdio-x.y  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # exitcode-stdio-x.y  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # exitcode-stdio-x.y  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # exitcode-stdio-x.y  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  # exitcode-stdio-x.y  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # exitcode-stdio-x.y  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  # exitcode-stdio-x.y  #20 (line in Coconut source)
class BenchmarkTypeUnknown(_coconut_union_BenchmarkType, _coconut.NamedTuple("BenchmarkTypeUnknown", [("name", 'str'), ("version", 'Version')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('name', 'version')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        name: str  #21 (line in Coconut source)
        version: Version  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, version,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'version'))  #21 (line in Coconut source)

if TYPE_CHECKING:  #14 (line in Coconut source)
    BenchmarkType: _coconut.typing.TypeAlias = BenchmarkTypeExe | BenchmarkTypeUnknown  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_BenchmarkType.__union_variants__ = (BenchmarkTypeExe, BenchmarkTypeUnknown)  #14 (line in Coconut source)
    _coconut_union_BenchmarkType.__union__ = _coconut_union_BenchmarkType  #14 (line in Coconut source)
    BenchmarkType = _coconut_union_BenchmarkType  #14 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    def _named(version: Version, name: str) -> BenchmarkType:  #35 (line in Coconut source)

        if name == "exitcode-stdio":  #37 (line in Coconut source)
            return BenchmarkTypeExe(version)  #37 (line in Coconut source)
        return BenchmarkTypeUnknown(name, version)  #38 (line in Coconut source)


#: benchmarkTypeExe :: BenchmarkType
else:  #35 (line in Coconut source)
    @_coconut_match_params('0 version, name', {"version": 'Version', "name": 'str', "return": 'BenchmarkType'})  #35 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        if not _coconut_match_check_1:  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("version" not in _coconut_match_kwargs):  #37 (line in Coconut source)
                if _coconut_match_args[1] == "exitcode-stdio":  #37 (line in Coconut source)
                    _coconut_match_set_name_version = _coconut_match_args[0]  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_1 = True  #37 (line in Coconut source)
            if _coconut_match_check_1:  #37 (line in Coconut source)
                version = _coconut_match_set_name_version  #37 (line in Coconut source)

                return BenchmarkTypeExe(version)  #37 (line in Coconut source)

        if not _coconut_match_check_1:  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("version" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("version")  #38 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #38 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_temp_4  #38 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_5  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_1 = True  #38 (line in Coconut source)
            if _coconut_match_check_1:  #38 (line in Coconut source)
                version = _coconut_match_set_name_version  #38 (line in Coconut source)
                name = _coconut_match_set_name_name  #38 (line in Coconut source)

                return BenchmarkTypeUnknown(name, version)  #38 (line in Coconut source)




        if _coconut_match_check_1 is False:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)




benchmarkTypeExe: BenchmarkType = BenchmarkTypeExe(mkVersion([1, 0]))  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)

#: knownBenchmarkTypes :: [BenchmarkType]
knownBenchmarkTypes: _coconut.typing.Sequence[BenchmarkType] = [benchmarkTypeExe,]  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)


__all__ = [  #48 (line in Coconut source)
    "BenchmarkType",  #49 (line in Coconut source)
    "BenchmarkTypeExe",  #50 (line in Coconut source)
    "benchmarkTypeExe",  #51 (line in Coconut source)
    "BenchmarkTypeUnknown",  #52 (line in Coconut source)
    "knownBenchmarkTypes"]  #53 (line in Coconut source)

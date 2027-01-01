#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdc17e2e6

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Internal/IO.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Internal.IO: what's sent to a GraphQL server, and what it
answers.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.Aeson import Object  #9 (line in Coconut source)
from prelude.Data.Aeson import Value  #9 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #9 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #9 (line in Coconut source)
import prelude.Data.Aeson as _A  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #11 (line in Coconut source)
import prelude.Data.Morpheus.Internal.AST as _AST  #12 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #13 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import resultOr  #13 (line in Coconut source)


class GQLRequest(_coconut.NamedTuple("GQLRequest", [("query", 'str'), ("operationName", 'Maybe[str]'), ("variables", 'Maybe[Value]')])):  #16 (line in Coconut source)
    """
    data GQLRequest = GQLRequest
      {operationName :: Maybe FieldName, query :: Text, variables :: Maybe Value}
    """  #24 (line in Coconut source)


    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('query', 'operationName', 'variables')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        query: str  #16 (line in Coconut source)
        operationName: Maybe[str]  #16 (line in Coconut source)
        variables: Maybe[Value]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (query, operationName, variables,) = _coconut.data_field_getters(3)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    def __new__(cls,  #16 (line in Coconut source)
        query: str,  #17 (line in Coconut source)
        operationName: Maybe[str]=nothing,  #18 (line in Coconut source)
        variables: Maybe[Value]=nothing):  #19 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (query, operationName, variables))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #16 (line in Coconut source)
        _field_defaults = {"operationName": __new__.__defaults__[0], "variables": __new__.__defaults__[1]}  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('query', 'operationName', 'variables'))  #16 (line in Coconut source)

class _coconut_union_GQLResponse(_coconut.union_base):  #27 (line in Coconut source)
    """
    data GQLResponse = Data ValidValue | Errors [GQLError]
    """  #30 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Data], _coconut.typing.Type[Errors]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GQLResponse]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('Data', 'Errors')  #27 (line in Coconut source)

    if TYPE_CHECKING:  #35 (line in Coconut source)
        @_coconut_tco  #35 (line in Coconut source)
        def __toJSON__(self: GQLResponse) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #35 (line in Coconut source)
                if _coconut.isinstance(self, Data) or _coconut.isinstance(self, Errors):  #35 (line in Coconut source)
                    pass  #35 (line in Coconut source)
                else:  #35 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #35 (line in Coconut source)
            if _coconut.isinstance(self, Data):  #37 (line in Coconut source)
                value = self.gqlData  #37 (line in Coconut source)
                return Object({"data": toJSON(value)})  #37 (line in Coconut source)
            if _coconut.isinstance(self, Errors):  #38 (line in Coconut source)
                errors = self.errors  #38 (line in Coconut source)
                return Object({"errors": toJSON(list(errors))})  #38 (line in Coconut source)

            raise _coconut.NotImplementedError  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        @_coconut_tco  #35 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Value'}, classdict=_coconut.locals())  #35 (line in Coconut source)
        def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #35 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #35 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
            if not _coconut_match_check_0:  #37 (line in Coconut source)
                if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #37 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Data):  #37 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Data and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Data, 'Data', 1)  #37 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #37 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_1[0]  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    value = _coconut_match_set_name_value  #37 (line in Coconut source)

                    return _coconut_tail_call_of(Object)({"data": toJSON(value)})  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Errors):  #38 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Errors and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Errors, 'Errors', 1)  #38 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_errors = _coconut_match_temp_3[0]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    errors = _coconut_match_set_name_errors  #38 (line in Coconut source)

                    return _coconut_tail_call_of(Object)({"errors": toJSON(list(errors))})  #38 (line in Coconut source)


            if _coconut_match_check_0 is False:  #35 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)




    @staticmethod  #40 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, GQLResponse]:  #41 (line in Coconut source)
        _coconut_case_match_to_0 = v  #42 (line in Coconut source)
        if not TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_sentinel  #43 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #43 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #43 (line in Coconut source)
            fields = _coconut.unmatched  #43 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #43 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Object, 'Object', 1)  # type: _coconut_matched_fields  #43 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #43 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_4[0]  #43 (line in Coconut source)
                _coconut_case_match_check_0 = True  #43 (line in Coconut source)
        if _coconut_case_match_check_0:  #43 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #43 (line in Coconut source)
        if _coconut_case_match_check_0 and not (list(fields) == ["data",]):  #43 (line in Coconut source)
            _coconut_case_match_check_0 = False  #43 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                assert list(fields) == ["data",]  #43 (line in Coconut source)
            return _coconut_tail_call_of(Right)(Data(_AST.replaceValue(fields["data"])))  #44 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #45 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut.unmatched  #45 (line in Coconut source)
                fields = _coconut.unmatched  #45 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_case_match_to_0 or _coconut.isinstance(_coconut_case_match_to_0, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object))):  #45 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Object, 'Object', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #45 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #45 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_5[0]  #45 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_case_match_check_0:  #45 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #45 (line in Coconut source)
            if _coconut_case_match_check_0 and not (list(fields) == ["errors",]):  #45 (line in Coconut source)
                _coconut_case_match_check_0 = False  #45 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #45 (line in Coconut source)
                if TYPE_CHECKING:  #45 (line in Coconut source)
                    assert list(fields) == ["errors",]  #45 (line in Coconut source)
                _coconut_case_match_to_1 = fromJSON(T.List[GQLError], fields["errors"])  #46 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #47 (line in Coconut source)
                if TYPE_CHECKING:  #47 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #47 (line in Coconut source)
                    _coconut_match_set_name_errors = _coconut.unmatched  #47 (line in Coconut source)
                    errors = _coconut.unmatched  #47 (line in Coconut source)
                if _coconut_isinstance(_coconut_case_match_to_1, _A.Success):  #47 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, _A.Success, '_A.Success', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #47 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut_match_temp_6[0]  #47 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #47 (line in Coconut source)
                if _coconut_case_match_check_1:  #47 (line in Coconut source)
                    errors = _coconut_match_set_name_errors  #47 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #47 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(Errors(errors))  #47 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #48 (line in Coconut source)
                    if TYPE_CHECKING:  #48 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #48 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut.unmatched  #48 (line in Coconut source)
                        message = _coconut.unmatched  #48 (line in Coconut source)
                    if _coconut_isinstance(_coconut_case_match_to_1, _A.Error):  #48 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, _A.Error, '_A.Error', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #48 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_7[0]  #48 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #48 (line in Coconut source)
                    if _coconut_case_match_check_1:  #48 (line in Coconut source)
                        message = _coconut_match_set_name_message  #48 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #48 (line in Coconut source)
                        return _coconut_tail_call_of(Left)(message)  #48 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #46 (line in Coconut source)
                    if TYPE_CHECKING:  #46 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #46 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(_A.Success, 1)[0] or _A.Success) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(_A.Error, 1)[0] or _A.Error):  #46 (line in Coconut source)
                            _coconut.match_already_handled()  #46 (line in Coconut source)
                        else:  #46 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_1)  #46 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_1)  #46 (line in Coconut source)

                raise _coconut_MatchError('match fromJSON(T.List[GQLError], fields["errors"]):', _coconut_case_match_to_1)  #46 (line in Coconut source)

        if TYPE_CHECKING:  #49 (line in Coconut source)
            fields = _coconut_sentinel  #49 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Invalid GraphQL Response")  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #27 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GQLResponse = _coconut.class_named(_coconut_py_str('GQLResponse'))(_coconut_union_GQLResponse)  #27 (line in Coconut source)
class Data(_coconut_union_GQLResponse, _coconut.NamedTuple("Data", [("gqlData", '_AST.Value')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('gqlData',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        gqlData: _AST.Value  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gqlData,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gqlData',))  #31 (line in Coconut source)
class Errors(_coconut_union_GQLResponse, _coconut.NamedTuple("Errors", [("errors", '_coconut.typing.Sequence[GQLError]')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('errors',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        errors: _coconut.typing.Sequence[GQLError]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errors,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errors',))  #32 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    GQLResponse: _coconut.typing.TypeAlias = Data | Errors  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union_GQLResponse.__union_variants__ = (Data, Errors)  #27 (line in Coconut source)
    _coconut_union_GQLResponse.__union__ = _coconut_union_GQLResponse  #27 (line in Coconut source)
    GQLResponse = _coconut_union_GQLResponse  #27 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def renderResponse(found: GQLResult[_AST.Value]) -> GQLResponse:  #52 (line in Coconut source)
    """
    renderResponse :: Result GQLError ValidValue -> GQLResponse
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(resultOr)(  #56 (line in Coconut source)
        lambda errors: Errors(sorted(errors, key=((lambda _coconut_obj: _coconut_obj.sort_key()) if TYPE_CHECKING else _coconut.operator.methodcaller("sort_key")))), Data, found)  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderResponse)  #52 (line in Coconut source)

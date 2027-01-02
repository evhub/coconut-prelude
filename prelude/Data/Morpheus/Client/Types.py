#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc745d77

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Client/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Client.Types: the base classes of the types that a client sends
and gets, as Data.Morpheus.Client.Generate writes them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

from prelude.base.deriving import constructors_of  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Data.Aeson import Null  #11 (line in Coconut source)
from prelude.Data.Aeson import Object  #11 (line in Coconut source)
from prelude.Data.Aeson import String  #11 (line in Coconut source)
from prelude.Data.Aeson import Value  #11 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #11 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #11 (line in Coconut source)
from prelude.Data.Aeson import withObject  #11 (line in Coconut source)
import prelude.Data.Aeson as _A  #12 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #13 (line in Coconut source)
from prelude.Data.Morpheus.Core import parseRequest  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import OperationType  #15 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import getOperationName  #15 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #16 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import GQLRequest  #17 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import resultOr  #18 (line in Coconut source)
from prelude.util import field_types  #19 (line in Coconut source)


class ClientObject():  #22 (line in Coconut source)
    """
    An object of a response, or of a request's input. Its fields' names are
    the schema's, except for those in __names__: {"type_": "type"}. If it's
    one of a few types that something can have, __only__ has the names of the
    schema's types that it's for, or __except__ those that it isn't for.
    """  #28 (line in Coconut source)
    __names__: T.Mapping[str, str] = {}  #29 (line in Coconut source)
    __only__: _coconut.typing.Optional[_coconut.typing.Sequence[str]] = None  #30 (line in Coconut source)
    __except__: _coconut.typing.Sequence[str] = ()  #31 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __toJSON__(self) -> Value:  #33 (line in Coconut source)
        return _coconut_tail_call_of(Object)({  #34 (line in Coconut source)
            self.__names__.get(name, name): value  #35 (line in Coconut source)
            for name, x in zip(T.cast(T.Any, self)._fields, T.cast(T.Any, self))  #36 (line in Coconut source)
            for value in [toJSON(x),]  #37 (line in Coconut source)
            if value != Null()})  #38 (line in Coconut source)


    @classmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __parseJSON__(cls, v: Value, *args: T.Any) -> Either[str, T.Any]:  #42 (line in Coconut source)
        return _coconut_tail_call_of(withObject)(cls.__name__, _coconut_partial(_object_of, cls, args), v)  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def _object_of(  #46 (line in Coconut source)
    cls: type[ClientObject],  #47 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #48 (line in Coconut source)
    obj: T.Mapping[str, Value]  #49 (line in Coconut source)
    ) -> Either[str, T.Any]:  #50 (line in Coconut source)
    _coconut_where_types_0 = field_types(cls, args)  #62 (line in Coconut source)
    _coconut_where_fields_0 = [(  #63 (line in Coconut source)
            parseJSON(_coconut_where_types_0[name], Null())  #65 (line in Coconut source)
            if key not in obj and _is_nullable(_coconut_where_types_0[name])  #66 (line in Coconut source)
            else _A.explicitParseField(_coconut_partial(parseJSON, _coconut_where_types_0[name]), obj, key))  #67 (line in Coconut source)
        for name in T.cast(T.Any, cls)._fields  #69 (line in Coconut source)
        for key in [cls.__names__.get(name, name),]]  #70 (line in Coconut source)


    if not _is_for(cls, obj.get("__typename")):  #53 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"expected {cls.__name__}, but it's of another type")  #52 (line in Coconut source)
    return _coconut_tail_call_of(reduce(  #54 (line in Coconut source)
            lambda done, x: done.__bind__(  #55 (line in Coconut source)
                lambda xs: x.__fmap__(lambda y: [*xs, y])),  #56 (line in Coconut source)
            _coconut_where_fields_0,  #58 (line in Coconut source)
            Right([])  #59 (line in Coconut source)
        ).__fmap__)(lambda xs: T.cast(T.Any, cls)(*xs))  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_object_of)  #46 (line in Coconut source)


def _is_nullable(tp: T.Any) -> bool:  #74 (line in Coconut source)
    return (isinstance)(parseJSON(tp, Null()), Right)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_nullable)  #74 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    def _is_for(cls: type[ClientObject], name: _coconut.typing.Optional[Value]) -> bool:  #77 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        if _coconut.isinstance(name, String):  #79 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(String)(name))[0]  #79 (line in Coconut source)
            return (_coconut_case_name_0 not in cls.__except__ if cls.__only__ is None else _coconut_case_name_0 in cls.__only__)  #80 (line in Coconut source)
        return cls.__only__ is None  #82 (line in Coconut source)


else:  #77 (line in Coconut source)
    @_coconut_match_params('2 cls, name', {"cls": 'type[ClientObject]', "name": '_coconut.typing.Optional[Value]', "return": 'bool'})  #77 (line in Coconut source)
    def _is_for(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("cls" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #79 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, String, 'String', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[0]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #79 (line in Coconut source)
                        _coconut_match_check_0 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, String, 'String', 1, ())  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #79 (line in Coconut source)
                name = _coconut_match_set_name_name  #79 (line in Coconut source)

                return (name not in cls.__except__ if cls.__only__ is None else name in cls.__only__)  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("cls" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_match_args[0]  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #82 (line in Coconut source)

                return cls.__only__ is None  #82 (line in Coconut source)



        if not _coconut_match_check_0:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_for', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #77 (line in Coconut source)




class ClientEnum():  #85 (line in Coconut source)
    """
    An enum, as a union whose constructors' names all start with its own:
    City has CityAthens, for Athens.
    """  #89 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def __toJSON__(self) -> Value:  #90 (line in Coconut source)
        return _coconut_tail_call_of(String)(_enum_name(type(self)))  #90 (line in Coconut source)


    @classmethod  #92 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def __parseJSON__(cls, v: Value, *_args: T.Any) -> Either[str, T.Any]:  #93 (line in Coconut source)
        _coconut_case_match_to_0 = v  #94 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #95 (line in Coconut source)
        if TYPE_CHECKING:  #95 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #95 (line in Coconut source)
            name = _coconut.unmatched  #95 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #95 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, String, 'String', 1)  # type: _coconut_matched_fields  #95 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #95 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_2[0]  #95 (line in Coconut source)
                _coconut_case_match_check_0 = True  #95 (line in Coconut source)
        if _coconut_case_match_check_0:  #95 (line in Coconut source)
            name = _coconut_match_set_name_name  #95 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #95 (line in Coconut source)
            _coconut_where_found_0 = {_enum_name(con): con for con in constructors_of(cls)}  #99 (line in Coconut source)
            if name in _coconut_where_found_0:  #96 (line in Coconut source)
                return _coconut_tail_call_of(Right)(_coconut_where_found_0[name]())  #96 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"{name} is Not Valid Union Constructor")  #97 (line in Coconut source)

        return _coconut_tail_call_of(Left)(f"{cls.__name__} should be a string")  #100 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #100 (line in Coconut source)

def _enum_name(con: type) -> str:  #103 (line in Coconut source)
    _coconut_where_base_0 = next(  #105 (line in Coconut source)
        (cls.__name__  #106 (line in Coconut source)
        for cls in con.__mro__[1:]  #107 (line in Coconut source)
        if con.__name__.startswith(cls.__name__)))  #108 (line in Coconut source)


    # What's asked:


    return con.__name__[len(_coconut_where_base_0):]  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enum_name)  #103 (line in Coconut source)


class RequestType(_coconut.NamedTuple("RequestType", [("requestName", 'str'), ("requestType", 'OperationType'), ("requestQuery", 'str'), ("requestArgs", 'T.Any')])):  #115 (line in Coconut source)
    """
    class RequestType a where
      type RequestArgs a :: Type
      __name  :: f a -> FieldName
      __query :: f a -> String
      __type  :: f a -> OperationType
    """  #127 (line in Coconut source)


    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('requestName', 'requestType', 'requestQuery', 'requestArgs')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        requestName: str  #115 (line in Coconut source)
        requestType: OperationType  #115 (line in Coconut source)
        requestQuery: str  #115 (line in Coconut source)
        requestArgs: T.Any  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestName, requestType, requestQuery, requestArgs,) = _coconut.data_field_getters(4)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestName', 'requestType', 'requestQuery', 'requestArgs'))  #115 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #130 (line in Coconut source)

def requestType(query: str, args: T.Any=None) -> (_coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_A_0]):  #130 (line in Coconut source)
    """
    Says what a type is the response to: the text of an operation, whose
    variables are the fields of args.

        @requestType("query GetHero($name: String!) { hero(name: $name) { age } }", GetHeroArgs)
        data GetHero(hero: GetHeroHero?) from ClientObject
    """  #137 (line in Coconut source)
    _coconut_where_operation_0 = resultOr(  #139 (line in Coconut source)
        lambda errors: error(f"""can't read the query: {', '.join([_coconut_obj.message for _coconut_obj in errors])}"""),  #140 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.operation) if TYPE_CHECKING else _coconut.operator.attrgetter("operation")),  #141 (line in Coconut source)
        parseRequest(GQLRequest(query)))  #142 (line in Coconut source)
    _coconut_where_found_1 = RequestType(  #144 (line in Coconut source)
        getOperationName(_coconut_where_operation_0.operationName),  #145 (line in Coconut source)
        _coconut_where_operation_0.operationType,  #146 (line in Coconut source)
        query,  #147 (line in Coconut source)
        args)  #148 (line in Coconut source)


    return _coconut_partial(_with_request, _coconut_where_found_1)  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestType)  #130 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #152 (line in Coconut source)

def _with_request(request: RequestType, tp: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #152 (line in Coconut source)
    T.cast(T.Any, tp).__request__ = request  # NOQA (as a decorator does)  #153 (line in Coconut source)
    return tp  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_request)  #152 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def requestOf(tp: T.Any) -> RequestType:  #157 (line in Coconut source)
    """What a type is the response to."""  #158 (line in Coconut source)
    if hasattr(tp, "__request__"):  #160 (line in Coconut source)
        return tp.__request__  #160 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"{tp.__name__} isn't a @requestType")  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestOf)  #157 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def toRequest(tp: T.Any, args: T.Any) -> GQLRequest:  #165 (line in Coconut source)
    """
    toRequest :: (RequestType a, ToJSON (RequestArgs a)) => Request a -> GQLRequest
    """  #168 (line in Coconut source)
    _coconut_where_request_0 = requestOf(tp)  #174 (line in Coconut source)


    # What's answered:


    return _coconut_tail_call_of(GQLRequest)(  #169 (line in Coconut source)
        _coconut_where_request_0.requestQuery,  #170 (line in Coconut source)
        Just(_coconut_where_request_0.requestName),  #171 (line in Coconut source)
        nothing if args == () else Just(toJSON(args)))  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRequest)  #165 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #180 (line in Coconut source)
class _coconut_union_FetchError(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_2]):  #180 (line in Coconut source)
    """
    data FetchError a
      = FetchErrorParseFailure String
      | FetchErrorProducedErrors GQLErrors (Maybe a)
      | FetchErrorNoResult
    """  #186 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    if TYPE_CHECKING:  #180 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_FetchError[_coconut.typing.Any]], ...]]'  #180 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FetchError[_coconut.typing.Any]]]'  #180 (line in Coconut source)
    else:  #180 (line in Coconut source)
        _coconut_union_variants = ('FetchErrorParseFailure', 'FetchErrorProducedErrors', 'FetchErrorNoResult')  #180 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FetchError = _coconut.class_named(_coconut_py_str('FetchError'))(_coconut_union_FetchError)  #180 (line in Coconut source)
if TYPE_CHECKING:  #187 (line in Coconut source)
    class _coconut_data_fields_FetchErrorParseFailure(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #187 (line in Coconut source)
        __match_args__ = ('message',)  #187 (line in Coconut source)
        def __new__(cls, message: 'str') -> 'FetchErrorParseFailure[_coconut.typing.Any]':  #187 (line in Coconut source)
            raise _coconut.NotImplementedError()  #187 (line in Coconut source)
        @_coconut.property  #187 (line in Coconut source)
        def message(self) -> 'str':  #187 (line in Coconut source)
            raise _coconut.NotImplementedError()  #187 (line in Coconut source)
else:  #187 (line in Coconut source)
    class _coconut_data_fields_FetchErrorParseFailure(_coconut.NamedTuple("FetchErrorParseFailure", [("message", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #187 (line in Coconut source)
        __slots__ = ()  #187 (line in Coconut source)
class FetchErrorParseFailure(_coconut_union_FetchError[_coconut_typevar_A_2], _coconut_data_fields_FetchErrorParseFailure[_coconut_typevar_A_2], _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('message',)  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        message: str  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #187 (line in Coconut source)
if TYPE_CHECKING:  #188 (line in Coconut source)
    class _coconut_data_fields_FetchErrorProducedErrors(_coconut.typing.Tuple['_coconut.typing.Sequence[GQLError]', 'Maybe[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #188 (line in Coconut source)
        __match_args__ = ('errors', 'result')  #188 (line in Coconut source)
        def __new__(cls, errors: '_coconut.typing.Sequence[GQLError]', result: 'Maybe[_coconut_typevar_A_2]'):  #188 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #188 (line in Coconut source)
        @_coconut.property  #188 (line in Coconut source)
        def errors(self) -> '_coconut.typing.Sequence[GQLError]':  #188 (line in Coconut source)
            raise _coconut.NotImplementedError()  #188 (line in Coconut source)
        @_coconut.property  #188 (line in Coconut source)
        def result(self) -> 'Maybe[_coconut_typevar_A_2]':  #188 (line in Coconut source)
            raise _coconut.NotImplementedError()  #188 (line in Coconut source)
else:  #188 (line in Coconut source)
    class _coconut_data_fields_FetchErrorProducedErrors(_coconut.NamedTuple("FetchErrorProducedErrors", [("errors", '_coconut.typing.Sequence[GQLError]'), ("result", 'Maybe[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #188 (line in Coconut source)
        __slots__ = ()  #188 (line in Coconut source)
class FetchErrorProducedErrors(_coconut_union_FetchError[_coconut_typevar_A_2], _coconut_data_fields_FetchErrorProducedErrors[_coconut_typevar_A_2], _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('errors', 'result')  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        errors: _coconut.typing.Sequence[GQLError]  #188 (line in Coconut source)
        result: Maybe[_coconut_typevar_A_2]  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errors, result,) = _coconut.data_field_getters(2)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errors', 'result'))  #188 (line in Coconut source)
class FetchErrorNoResult(_coconut_union_FetchError[_coconut_typevar_A_2], _coconut.collections.namedtuple("FetchErrorNoResult", ()), _coconut.union_variant):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ()  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)



if TYPE_CHECKING:  #180 (line in Coconut source)
    FetchError: _coconut.typing.TypeAlias = _coconut.typing.Union[FetchErrorParseFailure[_coconut_typevar_A_2], FetchErrorProducedErrors[_coconut_typevar_A_2], FetchErrorNoResult[_coconut_typevar_A_2]]  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    _coconut_union_FetchError.__union_variants__ = (FetchErrorParseFailure, FetchErrorProducedErrors, FetchErrorNoResult)  #180 (line in Coconut source)
    _coconut_union_FetchError.__union__ = _coconut_union_FetchError  #180 (line in Coconut source)
    FetchError = _coconut_union_FetchError  #180 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #192 (line in Coconut source)
if TYPE_CHECKING:  #192 (line in Coconut source)
    GQLClientResult = _coconut.TypeAliasType("GQLClientResult", 'Either[FetchError[_coconut_typevar_A_3], _coconut_typevar_A_3]', type_params=(_coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #192 (line in Coconut source)
else:  #192 (line in Coconut source)
    GQLClientResult = _coconut_type_alias('GQLClientResult', 'Either[FetchError[_coconut_typevar_A_3], _coconut_typevar_A_3]', _coconut.globals(), None, None, (_coconut_typevar_A_3,))  #192 (line in Coconut source)



_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #195 (line in Coconut source)
if TYPE_CHECKING:  #195 (line in Coconut source)
    class _coconut_data_fields_JSONResponse(_coconut.typing.Tuple['Maybe[_coconut_typevar_A_4]', '_coconut.typing.Sequence[GQLError]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #195 (line in Coconut source)
        __match_args__ = ('responseData', 'responseErrors')  #195 (line in Coconut source)
        def __new__(cls, responseData: 'Maybe[_coconut_typevar_A_4]', responseErrors: '_coconut.typing.Sequence[GQLError]'):  #195 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #195 (line in Coconut source)
        @_coconut.property  #195 (line in Coconut source)
        def responseData(self) -> 'Maybe[_coconut_typevar_A_4]':  #195 (line in Coconut source)
            raise _coconut.NotImplementedError()  #195 (line in Coconut source)
        @_coconut.property  #195 (line in Coconut source)
        def responseErrors(self) -> '_coconut.typing.Sequence[GQLError]':  #195 (line in Coconut source)
            raise _coconut.NotImplementedError()  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    class _coconut_data_fields_JSONResponse(_coconut.NamedTuple("JSONResponse", [("responseData", 'Maybe[_coconut_typevar_A_4]'), ("responseErrors", '_coconut.typing.Sequence[GQLError]')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #195 (line in Coconut source)
        __slots__ = ()  #195 (line in Coconut source)
class JSONResponse(_coconut_data_fields_JSONResponse[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #195 (line in Coconut source)
    """
    data JSONResponse a = JSONResponse {responseData :: Maybe a, responseErrors :: [GQLError]}
    """  #198 (line in Coconut source)

    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('responseData', 'responseErrors')  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        responseData: Maybe[_coconut_typevar_A_4]  #195 (line in Coconut source)
        responseErrors: _coconut.typing.Sequence[GQLError]  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (responseData, responseErrors,) = _coconut.data_field_getters(2)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)
    def __new__(cls, responseData: Maybe[_coconut_typevar_A_4], responseErrors: _coconut.typing.Sequence[GQLError]=()):  #195 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (responseData, responseErrors))  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #195 (line in Coconut source)
        _field_defaults = {"responseErrors": __new__.__defaults__[0]}  #195 (line in Coconut source)

    @staticmethod  #200 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=Value) -> Either[str, JSONResponse[T.Any]]:  #201 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("JSONResponse", _coconut_partial(_response, tp), v)  #202 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('responseData', 'responseErrors'))  #202 (line in Coconut source)

@do  #205 (line in Coconut source)
@_coconut_lazy_annotated  #206 (line in Coconut source)
async def _response(  #206 (line in Coconut source)
    tp: T.Any,  #207 (line in Coconut source)
    obj: T.Mapping[str, Value]  #208 (line in Coconut source)
    ) -> Either[str, JSONResponse[T.Any]]:  #209 (line in Coconut source)
    found = await _A.fieldMaybe(obj, "data", tp)  #210 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[GQLError]  #211 (line in Coconut source)
    errors = await _A.fieldMaybe(obj, "errors", _coconut.Annotated['_coconut.typing.Sequence[GQLError]', _coconut_type_expr_0])  #211 (line in Coconut source)
    return Right(JSONResponse(found, fromMaybe([], errors)))  #212 (line in Coconut source)



if TYPE_CHECKING:  #215 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def processResponse(response: JSONResponse[_coconut_typevar_A_5]) -> GQLClientResult[_coconut_typevar_A_5]:  #215 (line in Coconut source)
        """
    processResponse :: JSONResponse a -> Either (FetchError a) a
    """  #215 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        if _coconut.isinstance(response, JSONResponse) and _coconut.isinstance(response.responseErrors, _coconut.abc.Sequence) and not _coconut.isinstance(response.responseErrors, (_coconut.str, _coconut.bytes)) and _coconut.len(response.responseErrors) >= 1 and _coconut.bool():  #220 (line in Coconut source)
            found = response.responseData  #220 (line in Coconut source)
            errors = response.responseErrors  #220 (line in Coconut source)
            return Left(  #220 (line in Coconut source)
                FetchErrorProducedErrors(errors, found))  #221 (line in Coconut source)
        if _coconut.isinstance(response, JSONResponse) and _coconut.isinstance(response.responseData, Just) and _coconut.bool():  #223 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(response.responseData))[0]  #223 (line in Coconut source)
            return Right(x)  #223 (line in Coconut source)
        return Left(FetchErrorNoResult())  #224 (line in Coconut source)


else:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    @_coconut_match_params('1 response')  #215 (line in Coconut source)
    def processResponse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)
        """
    processResponse :: JSONResponse a -> Either (FetchError a) a
    """  #215 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #215 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
        if not _coconut_match_check_1:  #220 (line in Coconut source)
            if _coconut_match_args_len == 1:  #220 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, JSONResponse):  #220 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is JSONResponse and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, JSONResponse, 'JSONResponse', 2)  #220 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #220 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_4[0]  #220 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut_match_temp_4[1]  #220 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[1]  #220 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_5) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0)):  #220 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_5), _coconut_match_temp_5)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_5) is not _coconut.list else _coconut_match_temp_5  #220 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_6) >= 1:  #220 (line in Coconut source)
                                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                                    _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)
                found = _coconut_match_set_name_found  #220 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #220 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #220 (line in Coconut source)
                    errors, = _coconut_match_iterators_0.finish((0,), errors)  #220 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types))):  #220 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(JSONResponse(found, [_, *_] as errors))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #220 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #220 (line in Coconut source)
                    FetchErrorProducedErrors(errors, found))  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, JSONResponse):  #223 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is JSONResponse and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, JSONResponse, 'JSONResponse', 2)  #223 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #223 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #223 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #223 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                            if _coconut_match_temp_10 is not None:  #223 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #223 (line in Coconut source)
                                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                                    _coconut_match_check_1 = True  #223 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #223 (line in Coconut source)
                                _coconut_match_check_1 = None  #223 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)
                x = _coconut_match_set_name_x  #223 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #223 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #223 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #224 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #224 (line in Coconut source)

                return _coconut_tail_call_of(Left)(FetchErrorNoResult())  #224 (line in Coconut source)



        if not _coconut_match_check_1:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def processResponse[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #215 (line in Coconut source)




_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #227 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def decodeResponse(tp: type[_coconut_typevar_A_6], text: bytes) -> GQLClientResult[_coconut_typevar_A_6]:  #227 (line in Coconut source)
    """
    decodeResponse :: FromJSON a => ByteString -> Either (FetchError a) a
    """  #230 (line in Coconut source)
    _coconut_case_match_to_1 = _A.eitherDecode(T.cast(T.Any, JSONResponse)[tp], text)  #231 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #232 (line in Coconut source)
    if TYPE_CHECKING:  #232 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #232 (line in Coconut source)
        _coconut_match_set_name_response = _coconut.unmatched  #232 (line in Coconut source)
        response = _coconut.unmatched  #232 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #232 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        if _coconut_match_temp_11 is not None:  #232 (line in Coconut source)
            _coconut_match_set_name_response = _coconut_match_temp_11[0]  #232 (line in Coconut source)
            _coconut_case_match_check_1 = True  #232 (line in Coconut source)
    if _coconut_case_match_check_1:  #232 (line in Coconut source)
        response = _coconut_match_set_name_response  #232 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #232 (line in Coconut source)
        return _coconut_tail_call_of(processResponse)(response)  #232 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #233 (line in Coconut source)
            _coconut_match_set_name_message = _coconut.unmatched  #233 (line in Coconut source)
            message = _coconut.unmatched  #233 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #233 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #233 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_12[0]  #233 (line in Coconut source)
                _coconut_case_match_check_1 = True  #233 (line in Coconut source)
        if _coconut_case_match_check_1:  #233 (line in Coconut source)
            message = _coconut_match_set_name_message  #233 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #233 (line in Coconut source)
            return _coconut_tail_call_of(Left)(FetchErrorParseFailure(message))  #233 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #231 (line in Coconut source)
        if TYPE_CHECKING:  #231 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #231 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #231 (line in Coconut source)
                _coconut.match_already_handled()  #231 (line in Coconut source)
            else:  #231 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #231 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #231 (line in Coconut source)

    raise _coconut_MatchError('match _A.eitherDecode(T.cast(T.Any, JSONResponse)[tp], text):', _coconut_case_match_to_1)  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeResponse)  #227 (line in Coconut source)


__all__ = [  #236 (line in Coconut source)
    "ClientEnum",  #237 (line in Coconut source)
    "ClientObject",  #238 (line in Coconut source)
    "decodeResponse",  #239 (line in Coconut source)
    "FetchError",  #240 (line in Coconut source)
    "FetchErrorNoResult",  #241 (line in Coconut source)
    "FetchErrorParseFailure",  #242 (line in Coconut source)
    "FetchErrorProducedErrors",  #243 (line in Coconut source)
    "GQLClientResult",  #244 (line in Coconut source)
    "JSONResponse",  #245 (line in Coconut source)
    "processResponse",  #246 (line in Coconut source)
    "requestOf",  #247 (line in Coconut source)
    "RequestType",  #248 (line in Coconut source)
    "requestType",  #249 (line in Coconut source)
    "toRequest"]  #250 (line in Coconut source)

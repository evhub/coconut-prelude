#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x780b92f5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/JSONRPC/Data.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.JSONRPC.Data: the messages of JSON-RPC, and types for what's in them.

A union of the requests that there are, or a data type by itself, says what they
are called, and what they take:

    union Req:
        data Time()
        data Add(x: int, y: int)

Add(1, 2) is the method "add" with the parameters {"x": 1, "y": 2}, for which
[1, 2] does as well when it's received. To call one something else, give it an
__rpcMethod__ = "math/add", and if it has no response, __isNotif__ = True. Or
for full control, define __requestMethod__(self), __requestIsNotif__(self), and a
static __parseParams__(method), which gives a Maybe of a parser.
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.base.instances import defines  #22 (line in Coconut source)
from prelude.base.instances import method  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import either  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Data.Aeson import Array  #26 (line in Coconut source)
from prelude.Data.Aeson import Null  #26 (line in Coconut source)
from prelude.Data.Aeson import Number  #26 (line in Coconut source)
from prelude.Data.Aeson import Object  #26 (line in Coconut source)
from prelude.Data.Aeson import String  #26 (line in Coconut source)
from prelude.Data.Aeson import Value  #26 (line in Coconut source)
from prelude.Data.Aeson import encode  #26 (line in Coconut source)
from prelude.Data.Aeson import field  #26 (line in Coconut source)
from prelude.Data.Aeson import fieldMaybe  #26 (line in Coconut source)
from prelude.Data.Aeson import object as _object  #26 (line in Coconut source)
from prelude.Data.Aeson import parseFail  #26 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #26 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #26 (line in Coconut source)
from prelude.Data.Aeson import withObject  #26 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #42 (line in Coconut source)
from prelude.typevars import TypeForm  #43 (line in Coconut source)
from prelude.util import _union_variants  #44 (line in Coconut source)
from prelude.util import type_parts  #44 (line in Coconut source)

#: type Method = Text
if TYPE_CHECKING:  #47 (line in Coconut source)
    Method = _coconut.TypeAliasType("Method", 'str')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    Method = _coconut_type_alias('Method', 'str', _coconut.globals())  #47 (line in Coconut source)



class _coconut_union_Ver(_coconut.union_base):  #50 (line in Coconut source)
    """
    data Ver = V1 | V2
    """  #53 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[V1], _coconut.typing.Type[V2]], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Ver]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('V1', 'V2')  #50 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Ver = _coconut.class_named(_coconut_py_str('Ver'))(_coconut_union_Ver)  #50 (line in Coconut source)
class V1(_coconut_union_Ver, _coconut.collections.namedtuple("V1", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class V2(_coconut_union_Ver, _coconut.collections.namedtuple("V2", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)



if TYPE_CHECKING:  #50 (line in Coconut source)
    Ver: _coconut.typing.TypeAlias = V1 | V2  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_Ver.__union_variants__ = (V1, V2)  #50 (line in Coconut source)
    _coconut_union_Ver.__union__ = _coconut_union_Ver  #50 (line in Coconut source)
    Ver = _coconut_union_Ver  #50 (line in Coconut source)

class _coconut_union_Id(_coconut.union_base):  #58 (line in Coconut source)
    """
    data Id = IdInt {getIdInt :: Int} | IdTxt {getIdTxt :: Text}
    """  #61 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[IdInt], _coconut.typing.Type[IdTxt]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Id]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('IdInt', 'IdTxt')  #58 (line in Coconut source)

    @_coconut_tco  #66 (line in Coconut source)
    def __toJSON__(self: Id) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(self[0])  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, Id]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(_parse_id)(v)  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __toEnum__(n: int) -> Id:  #72 (line in Coconut source)
        return IdInt(n)  #72 (line in Coconut source)


    def __fromEnum__(self: Id) -> int:  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
        return self[0]  # type: ignore  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #58 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Id = _coconut.class_named(_coconut_py_str('Id'))(_coconut_union_Id)  #58 (line in Coconut source)
class IdInt(_coconut_union_Id, _coconut.NamedTuple("IdInt", [("getIdInt", 'int')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('getIdInt',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        getIdInt: int  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getIdInt,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getIdInt',))  #62 (line in Coconut source)
class IdTxt(_coconut_union_Id, _coconut.NamedTuple("IdTxt", [("getIdTxt", 'str')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('getIdTxt',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        getIdTxt: str  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getIdTxt,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getIdTxt',))  #63 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    Id: _coconut.typing.TypeAlias = IdInt | IdTxt  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_Id.__union_variants__ = (IdInt, IdTxt)  #58 (line in Coconut source)
    _coconut_union_Id.__union__ = _coconut_union_Id  #58 (line in Coconut source)
    Id = _coconut_union_Id  #58 (line in Coconut source)

if TYPE_CHECKING:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def _parse_id(v: Value) -> Either[str, Id]:  #77 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        if _coconut.isinstance(v, String):  #79 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(String)(v))[0]  #79 (line in Coconut source)
            return Right(IdTxt(text))  #79 (line in Coconut source)
        if _coconut.isinstance(v, Number):  #80 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Number)(v))[0]  #80 (line in Coconut source)
            if n == int(n):  #80 (line in Coconut source)
                return Right(IdInt(int(n)))  #80 (line in Coconut source)
        return parseFail("an id is an integer or a string")  #81 (line in Coconut source)


else:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    @_coconut_match_params('1 v', {"v": 'Value', "return": 'Either[str, Id]'})  #77 (line in Coconut source)
    def _parse_id(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #79 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, String, 'String', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #79 (line in Coconut source)
                        _coconut_match_check_0 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, String, 'String', 1, ())  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                text = _coconut_match_set_name_text  #79 (line in Coconut source)

                return _coconut_tail_call_of(Right)(IdTxt(text))  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number)):  #80 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Number, 'Number', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #80 (line in Coconut source)
                        _coconut_match_check_0 = None  #80 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Number, 'Number', 1, ())  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                n = _coconut_match_set_name_n  #80 (line in Coconut source)
                if n == int(n):  #80 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(IdInt(int(n)))  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut_match_check_0 = False  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)

                return _coconut_tail_call_of(parseFail)("an id is an integer or a string")  #81 (line in Coconut source)



        if not _coconut_match_check_0:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_id', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #77 (line in Coconut source)




def fromId(id_: Id) -> str:  #84 (line in Coconut source)
    """
    fromId :: Id -> String
    """  #87 (line in Coconut source)
    return str(id_[0])  #88 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromId)  #84 (line in Coconut source)


class _coconut_union_AnyErrorObj(_coconut.union_base):  #94 (line in Coconut source)
    """
    data ErrorObj
        = ErrorObj {getErrMsg :: String, getErrCode :: Int, getErrData :: Value}
        | ErrorVal {getErrData :: Value}
    -- an ErrorVal is anything else that version 1 allows
    """  #100 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    if TYPE_CHECKING:  #94 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ErrorObj], _coconut.typing.Type[ErrorVal]], ...]]'  #94 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyErrorObj]]'  #94 (line in Coconut source)
    else:  #94 (line in Coconut source)
        _coconut_union_variants = ('ErrorObj', 'ErrorVal')  #94 (line in Coconut source)

    if TYPE_CHECKING:  #105 (line in Coconut source)
        @_coconut_tco  #105 (line in Coconut source)
        def __toJSON__(self: AnyErrorObj) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #105 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #105 (line in Coconut source)
                if _coconut.isinstance(self, ErrorVal) or _coconut.isinstance(self, ErrorObj):  #105 (line in Coconut source)
                    pass  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #105 (line in Coconut source)
            if _coconut.isinstance(self, ErrorVal):  #107 (line in Coconut source)
                v = self.getErrData  #107 (line in Coconut source)
                return v  #107 (line in Coconut source)
            if _coconut.isinstance(self, ErrorObj):  #108 (line in Coconut source)
                message = self.getErrMsg  #108 (line in Coconut source)
                code = self.getErrCode  #108 (line in Coconut source)
                data = self.getErrData  #108 (line in Coconut source)
                return _object(  #108 (line in Coconut source)
                    [("message", message), ("code", code)]  #109 (line in Coconut source)
                    + ([] if data == Null() else [("data", data),]))  #110 (line in Coconut source)

            raise _coconut.NotImplementedError  #105 (line in Coconut source)
    else:  #105 (line in Coconut source)
        @_coconut_tco  #105 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Value'}, classdict=_coconut.locals())  #105 (line in Coconut source)
        def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #105 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #105 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #105 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
            if not _coconut_match_check_1:  #107 (line in Coconut source)
                if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, ErrorVal):  #107 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is ErrorVal and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, ErrorVal, 'ErrorVal', 1)  #107 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #107 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_5[0]  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_1 = True  #107 (line in Coconut source)
                if _coconut_match_check_1:  #107 (line in Coconut source)
                    v = _coconut_match_set_name_v  #107 (line in Coconut source)

                    return v  #107 (line in Coconut source)

            if not _coconut_match_check_1:  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, ErrorObj):  #108 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ErrorObj and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, ErrorObj, 'ErrorObj', 3)  #108 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #108 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_7[0]  #108 (line in Coconut source)
                            _coconut_match_set_name_code = _coconut_match_temp_7[1]  #108 (line in Coconut source)
                            _coconut_match_set_name_data = _coconut_match_temp_7[2]  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_1 = True  #108 (line in Coconut source)
                if _coconut_match_check_1:  #108 (line in Coconut source)
                    message = _coconut_match_set_name_message  #108 (line in Coconut source)
                    code = _coconut_match_set_name_code  #108 (line in Coconut source)
                    data = _coconut_match_set_name_data  #108 (line in Coconut source)

                    return _coconut_tail_call_of(_object)(  #108 (line in Coconut source)
                        [("message", message), ("code", code)]  #109 (line in Coconut source)
                        + ([] if data == Null() else [("data", data),]))  #110 (line in Coconut source)


            if _coconut_match_check_1 is False:  #105 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




    @staticmethod  #113 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, AnyErrorObj]:  #114 (line in Coconut source)
        return _coconut_tail_call_of(_parse_error)(v)  #114 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyErrorObj = _coconut.class_named(_coconut_py_str('AnyErrorObj'))(_coconut_union_AnyErrorObj)  #94 (line in Coconut source)
class ErrorObj(_coconut_union_AnyErrorObj, _coconut.NamedTuple("ErrorObj", [("getErrMsg", 'str'), ("getErrCode", 'int'), ("getErrData", 'Value')]), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('getErrMsg', 'getErrCode', 'getErrData')  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        getErrMsg: str  #101 (line in Coconut source)
        getErrCode: int  #101 (line in Coconut source)
        getErrData: Value  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getErrMsg, getErrCode, getErrData,) = _coconut.data_field_getters(3)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    def __new__(cls, getErrMsg: str, getErrCode: int, getErrData: Value=Null()):  #101 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getErrMsg, getErrCode, getErrData))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #101 (line in Coconut source)
        _field_defaults = {"getErrData": __new__.__defaults__[0]}  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getErrMsg', 'getErrCode', 'getErrData'))  #101 (line in Coconut source)
class ErrorVal(_coconut_union_AnyErrorObj, _coconut.NamedTuple("ErrorVal", [("getErrData", 'Value')]), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('getErrData',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        getErrData: Value  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getErrData,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getErrData',))  #102 (line in Coconut source)

if TYPE_CHECKING:  #94 (line in Coconut source)
    AnyErrorObj: _coconut.typing.TypeAlias = ErrorObj | ErrorVal  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    _coconut_union_AnyErrorObj.__union_variants__ = (ErrorObj, ErrorVal)  #94 (line in Coconut source)
    _coconut_union_AnyErrorObj.__union__ = _coconut_union_AnyErrorObj  #94 (line in Coconut source)
    AnyErrorObj = _coconut_union_AnyErrorObj  #94 (line in Coconut source)

if TYPE_CHECKING:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def _parse_error(v: Value) -> Either[str, AnyErrorObj]:  #117 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #119 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_0):  #119 (line in Coconut source)
            return parseFail("an error can't be null")  #119 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #120 (line in Coconut source)
            o = _coconut.data_fields_tuple(_coconut.fields_of(Object)(v))[0]  #120 (line in Coconut source)
            _coconut_case_v_0 = v  #120 (line in Coconut source)
            return either(const(Right(ErrorVal(_coconut_case_v_0))), Right, _error_of(o))  #120 (line in Coconut source)
        return Right(ErrorVal(v))  #121 (line in Coconut source)


else:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": 'Value', "return": 'Either[str, AnyErrorObj]'})  #117 (line in Coconut source)
    def _parse_error(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
        if not _coconut_match_check_2:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #119 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Null, 'Null', 0)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_2 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #119 (line in Coconut source)
                        _coconut_match_check_2 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Null, 'Null', 0, ())  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)

                return _coconut_tail_call_of(parseFail)("an error can't be null")  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #120 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_10  #120 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Object, 'Object', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_o = _coconut_match_temp_11[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_2 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #120 (line in Coconut source)
                        _coconut_match_check_2 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Object, 'Object', 1, ())  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                v = _coconut_match_set_name_v  #120 (line in Coconut source)
                o = _coconut_match_set_name_o  #120 (line in Coconut source)

                return _coconut_tail_call_of(either)(const(Right(ErrorVal(v))), Right, _error_of(o))  #120 (line in Coconut source)

        if not _coconut_match_check_2:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #121 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_12  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                v = _coconut_match_set_name_v  #121 (line in Coconut source)

                return _coconut_tail_call_of(Right)(ErrorVal(v))  #121 (line in Coconut source)



        if not _coconut_match_check_2:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_error', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #117 (line in Coconut source)




@do  #124 (line in Coconut source)
@_coconut_lazy_annotated  #125 (line in Coconut source)
async def _error_of(o: T.Mapping[str, Value]) -> Either[str, AnyErrorObj]:  #125 (line in Coconut source)
    message = await field(o, "message", str)  #126 (line in Coconut source)
    code = await field(o, "code", int)  #127 (line in Coconut source)
    data = await fieldMaybe(o, "data", Value)  #128 (line in Coconut source)
    return Right(ErrorObj(message, code, fromMaybe(Null(), data)))  #129 (line in Coconut source)



if TYPE_CHECKING:  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    def fromError(err: AnyErrorObj) -> str:  #132 (line in Coconut source)
        """
    fromError :: ErrorObj -> String
    """  #132 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #132 (line in Coconut source)
            if _coconut.isinstance(err, ErrorObj) or _coconut.isinstance(err, ErrorVal):  #132 (line in Coconut source)
                pass  #132 (line in Coconut source)
            else:  #132 (line in Coconut source)
                _coconut.match_must_be_total(err)  #132 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        if _coconut.isinstance(err, ErrorObj):  #137 (line in Coconut source)
            message = err.getErrMsg  #137 (line in Coconut source)
            code = err.getErrCode  #137 (line in Coconut source)
            data = err.getErrData  #137 (line in Coconut source)
            return f"{code}: {message}: {_as_text(data)}"  #137 (line in Coconut source)
        if _coconut.isinstance(err, ErrorVal) and _coconut.isinstance(err.getErrData, String) and _coconut.bool():  #138 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(String)(err.getErrData))[0]  #138 (line in Coconut source)
            return text  #138 (line in Coconut source)
        if _coconut.isinstance(err, ErrorVal):  #139 (line in Coconut source)
            v = _coconut_sentinel  #139 (line in Coconut source)
            return _as_text(v)  #139 (line in Coconut source)


        raise _coconut.NotImplementedError  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    @_coconut_match_params('1 err', {"err": 'AnyErrorObj', "return": 'str'})  #132 (line in Coconut source)
    def fromError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)
        """
    fromError :: ErrorObj -> String
    """  #132 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #132 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
        if not _coconut_match_check_3:  #137 (line in Coconut source)
            if _coconut_match_args_len == 1:  #137 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, ErrorObj):  #137 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is ErrorObj and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, ErrorObj, 'ErrorObj', 3)  #137 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #137 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_14[0]  #137 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_14[1]  #137 (line in Coconut source)
                        _coconut_match_set_name_data = _coconut_match_temp_14[2]  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_3 = True  #137 (line in Coconut source)
            if _coconut_match_check_3:  #137 (line in Coconut source)
                message = _coconut_match_set_name_message  #137 (line in Coconut source)
                code = _coconut_match_set_name_code  #137 (line in Coconut source)
                data = _coconut_match_set_name_data  #137 (line in Coconut source)

                return f"{code}: {message}: {_as_text(data)}"  #137 (line in Coconut source)

        if not _coconut_match_check_3:  #138 (line in Coconut source)
            if not TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], ErrorVal)) if _coconut_match_args_len == 1 else False  #138 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #138 (line in Coconut source)
                if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #138 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, ErrorVal)):  #138 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is ErrorVal and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, ErrorVal, 'ErrorVal', 1)  #138 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #138 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #138 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_17, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #138 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, String, 'String', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                                if _coconut_match_temp_18 is not None:  #138 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_18[0]  #138 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                        _coconut_match_check_3 = True  #138 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #138 (line in Coconut source)
                                    _coconut_match_check_3 = None  #138 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_17, String, 'String', 1, ())  #138 (line in Coconut source)
                if _coconut_match_check_3:  #138 (line in Coconut source)
                    text = _coconut_match_set_name_text  #138 (line in Coconut source)

                    return text  #138 (line in Coconut source)

        if not _coconut_match_check_3:  #139 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #139 (line in Coconut source)
                if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #139 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_19, ErrorVal)):  #139 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is ErrorVal and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, ErrorVal, 'ErrorVal', 1)  #139 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #139 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_20[0]  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_3 = True  #139 (line in Coconut source)
                if _coconut_match_check_3:  #139 (line in Coconut source)
                    v = _coconut_match_set_name_v  #139 (line in Coconut source)

                    return _coconut_tail_call_of(_as_text)(v)  #139 (line in Coconut source)



        if not _coconut_match_check_3:  #132 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromError', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #132 (line in Coconut source)




@_coconut_tco  #142 (line in Coconut source)
def _as_text(v: Value) -> str:  #142 (line in Coconut source)
    return _coconut_tail_call_of(encode(v).decode)()  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_text)  #142 (line in Coconut source)


def errorParse(s: bytes) -> AnyErrorObj:  #145 (line in Coconut source)
    """
    errorParse :: ByteString -> ErrorObj
    """  #148 (line in Coconut source)
    return ErrorObj("Parse error", -32700, String(s.decode("utf-8", "replace")))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorParse)  #145 (line in Coconut source)


def errorInvalid(v: Value) -> AnyErrorObj:  #152 (line in Coconut source)
    """
    errorInvalid :: Value -> ErrorObj
    """  #155 (line in Coconut source)
    return ErrorObj("Invalid request", -32600, v)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorInvalid)  #152 (line in Coconut source)


def errorParams(v: Value, problem: str) -> AnyErrorObj:  #159 (line in Coconut source)
    """
    errorParams :: Value -> String -> ErrorObj
    """  #162 (line in Coconut source)
    return ErrorObj("Invalid params: " + problem, -32602, v)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorParams)  #159 (line in Coconut source)


def errorMethod(name: Method) -> AnyErrorObj:  #166 (line in Coconut source)
    """
    errorMethod :: Method -> ErrorObj
    """  #169 (line in Coconut source)
    return ErrorObj("Method not found", -32601, String(name))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorMethod)  #166 (line in Coconut source)


def errorId(id_: Id) -> AnyErrorObj:  #173 (line in Coconut source)
    """
    errorId :: Id -> ErrorObj
    """  #176 (line in Coconut source)
    return ErrorObj("Id not recognized", -32000, toJSON(id_))  #177 (line in Coconut source)


# Requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorId)  #173 (line in Coconut source)


def _versioned(ver: Ver) -> T.List[(_coconut.typing.Tuple[str, T.Any])]:  #183 (line in Coconut source)
    return [("jsonrpc", "2.0"),] if ver == V2() else []  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_versioned)  #183 (line in Coconut source)


def _parse_ver(o: T.Mapping[str, Value]) -> Ver:  #187 (line in Coconut source)
    return V2() if o.get("jsonrpc") == String("2.0") else V1()  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_ver)  #187 (line in Coconut source)


class _coconut_union_AnyRequest(_coconut.union_base):  #191 (line in Coconut source)
    """
    data Request
        = Request {getReqVer :: Ver, getReqMethod :: Method, getReqParams :: Value, getReqId :: Id}
        | Notif {getReqVer :: Ver, getReqMethod :: Method, getReqParams :: Value}
    -- a Notif is a request that isn't answered
    """  #197 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    if TYPE_CHECKING:  #191 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Request], _coconut.typing.Type[Notif]], ...]]'  #191 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyRequest]]'  #191 (line in Coconut source)
    else:  #191 (line in Coconut source)
        _coconut_union_variants = ('Request', 'Notif')  #191 (line in Coconut source)

    if TYPE_CHECKING:  #202 (line in Coconut source)
        @_coconut_tco  #202 (line in Coconut source)
        def __toJSON__(self: AnyRequest) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #202 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #202 (line in Coconut source)
                if _coconut.isinstance(self, Request) or _coconut.isinstance(self, Notif):  #202 (line in Coconut source)
                    pass  #202 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #202 (line in Coconut source)
            if _coconut.isinstance(self, Request):  #204 (line in Coconut source)
                _coconut_case_ver_0 = self.getReqVer  #204 (line in Coconut source)
                _coconut_case_name_0 = self.getReqMethod  #204 (line in Coconut source)
                _coconut_case_params_0 = self.getReqParams  #204 (line in Coconut source)
                id_ = self.getReqId  #204 (line in Coconut source)
                return _request_json(_coconut_case_ver_0, _coconut_case_name_0, _coconut_case_params_0, [("id", id_),])  #205 (line in Coconut source)
            if _coconut.isinstance(self, Notif) and _coconut.isinstance(self.getReqVer, V1) and _coconut.bool():  #206 (line in Coconut source)
                _coconut_case_ver_1 = self.getReqVer  #206 (line in Coconut source)
                _coconut_case_name_1 = self.getReqMethod  #206 (line in Coconut source)
                _coconut_case_params_1 = self.getReqParams  #206 (line in Coconut source)
                return _request_json(_coconut_case_ver_1, _coconut_case_name_1, _coconut_case_params_1, [("id", None),])  #207 (line in Coconut source)
            if _coconut.isinstance(self, Notif):  #208 (line in Coconut source)
                _coconut_case_ver_2 = _coconut_sentinel  #208 (line in Coconut source)
                _coconut_case_name_2 = self.getReqMethod  #208 (line in Coconut source)
                _coconut_case_params_2 = self.getReqParams  #208 (line in Coconut source)
                return _request_json(_coconut_case_ver_2, _coconut_case_name_2, _coconut_case_params_2, [])  #208 (line in Coconut source)

            raise _coconut.NotImplementedError  #202 (line in Coconut source)
    else:  #202 (line in Coconut source)
        @_coconut_tco  #202 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Value'}, classdict=_coconut.locals())  #202 (line in Coconut source)
        def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #202 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #202 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #202 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
            if not _coconut_match_check_4:  #204 (line in Coconut source)
                if _coconut_match_args_len == 1:  #204 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #204 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Request):  #204 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Request and _coconut.len(_coconut_match_temp_21) == 4 else _coconut_match_data_fields(_coconut_match_temp_21, Request, 'Request', 4)  #204 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #204 (line in Coconut source)
                            _coconut_match_set_name_ver = _coconut_match_temp_22[0]  #204 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_22[1]  #204 (line in Coconut source)
                            _coconut_match_set_name_params = _coconut_match_temp_22[2]  #204 (line in Coconut source)
                            _coconut_match_set_name_id_ = _coconut_match_temp_22[3]  #204 (line in Coconut source)
                            if not _coconut_match_kwargs:  #204 (line in Coconut source)
                                _coconut_match_check_4 = True  #204 (line in Coconut source)
                if _coconut_match_check_4:  #204 (line in Coconut source)
                    ver = _coconut_match_set_name_ver  #204 (line in Coconut source)
                    name = _coconut_match_set_name_name  #204 (line in Coconut source)
                    params = _coconut_match_set_name_params  #204 (line in Coconut source)
                    id_ = _coconut_match_set_name_id_  #204 (line in Coconut source)

                    return _coconut_tail_call_of(_request_json)(ver, name, params, [("id", id_),])  #205 (line in Coconut source)

            if not _coconut_match_check_4:  #206 (line in Coconut source)
                if not TYPE_CHECKING:  #206 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Notif)) if _coconut_match_args_len == 1 else False  #206 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #206 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[0]  #206 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_23, Notif)):  #206 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Notif and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, Notif, 'Notif', 3)  #206 (line in Coconut source)
                            if _coconut_match_temp_24 is not None:  #206 (line in Coconut source)
                                _coconut_match_set_name_ver = _coconut_match_temp_24[0]  #206 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_temp_24[0]  #206 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_24[1]  #206 (line in Coconut source)
                                _coconut_match_set_name_params = _coconut_match_temp_24[2]  #206 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_25, V1):  #206 (line in Coconut source)
                                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is V1 and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, V1, 'V1', 0)  #206 (line in Coconut source)
                                    if _coconut_match_temp_26 is not None:  #206 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                                            _coconut_match_check_4 = True  #206 (line in Coconut source)
                    if _coconut_match_check_4:  #206 (line in Coconut source)
                        ver = _coconut_match_set_name_ver  #206 (line in Coconut source)
                        name = _coconut_match_set_name_name  #206 (line in Coconut source)
                        params = _coconut_match_set_name_params  #206 (line in Coconut source)

                        return _coconut_tail_call_of(_request_json)(ver, name, params, [("id", None),])  #207 (line in Coconut source)

            if not _coconut_match_check_4:  #208 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #208 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[0]  #208 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_27, Notif)):  #208 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Notif and _coconut.len(_coconut_match_temp_27) == 3 else _coconut_match_data_fields(_coconut_match_temp_27, Notif, 'Notif', 3)  #208 (line in Coconut source)
                            if _coconut_match_temp_28 is not None:  #208 (line in Coconut source)
                                _coconut_match_set_name_ver = _coconut_match_temp_28[0]  #208 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_28[1]  #208 (line in Coconut source)
                                _coconut_match_set_name_params = _coconut_match_temp_28[2]  #208 (line in Coconut source)
                                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                                    _coconut_match_check_4 = True  #208 (line in Coconut source)
                    if _coconut_match_check_4:  #208 (line in Coconut source)
                        ver = _coconut_match_set_name_ver  #208 (line in Coconut source)
                        name = _coconut_match_set_name_name  #208 (line in Coconut source)
                        params = _coconut_match_set_name_params  #208 (line in Coconut source)

                        return _coconut_tail_call_of(_request_json)(ver, name, params, [])  #208 (line in Coconut source)


            if _coconut_match_check_4 is False:  #202 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #202 (line in Coconut source)




    @staticmethod  #210 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, AnyRequest]:  #211 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("request", _parse_request, v)  #212 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #191 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyRequest = _coconut.class_named(_coconut_py_str('AnyRequest'))(_coconut_union_AnyRequest)  #191 (line in Coconut source)
class Request(_coconut_union_AnyRequest, _coconut.NamedTuple("Request", [("getReqVer", 'Ver'), ("getReqMethod", 'Method'), ("getReqParams", 'Value'), ("getReqId", 'Id')]), _coconut.union_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('getReqVer', 'getReqMethod', 'getReqParams', 'getReqId')  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        getReqVer: Ver  #198 (line in Coconut source)
        getReqMethod: Method  #198 (line in Coconut source)
        getReqParams: Value  #198 (line in Coconut source)
        getReqId: Id  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getReqVer, getReqMethod, getReqParams, getReqId,) = _coconut.data_field_getters(4)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getReqVer', 'getReqMethod', 'getReqParams', 'getReqId'))  #198 (line in Coconut source)
class Notif(_coconut_union_AnyRequest, _coconut.NamedTuple("Notif", [("getReqVer", 'Ver'), ("getReqMethod", 'Method'), ("getReqParams", 'Value')]), _coconut.union_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('getReqVer', 'getReqMethod', 'getReqParams')  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        getReqVer: Ver  #199 (line in Coconut source)
        getReqMethod: Method  #199 (line in Coconut source)
        getReqParams: Value  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getReqVer, getReqMethod, getReqParams,) = _coconut.data_field_getters(3)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getReqVer', 'getReqMethod', 'getReqParams'))  #199 (line in Coconut source)

if TYPE_CHECKING:  #191 (line in Coconut source)
    AnyRequest: _coconut.typing.TypeAlias = Request | Notif  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    _coconut_union_AnyRequest.__union_variants__ = (Request, Notif)  #191 (line in Coconut source)
    _coconut_union_AnyRequest.__union__ = _coconut_union_AnyRequest  #191 (line in Coconut source)
    AnyRequest = _coconut_union_AnyRequest  #191 (line in Coconut source)

@_coconut_tco  #215 (line in Coconut source)
def _request_json(  #215 (line in Coconut source)
    ver: Ver,  #216 (line in Coconut source)
    name: Method,  #217 (line in Coconut source)
    params: Value,  #218 (line in Coconut source)
    id_: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]  #219 (line in Coconut source)
    ) -> Value:  #220 (line in Coconut source)
    return _coconut_tail_call_of(_object)([  #220 (line in Coconut source)
        *_versioned(ver),  #221 (line in Coconut source)
        ("method", name),  #222 (line in Coconut source)
        *id_,  #223 (line in Coconut source)
        *([("params", params),] if ver == V1() or params != Null() else [])])  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request_json)  #215 (line in Coconut source)


@do  #228 (line in Coconut source)
@_coconut_lazy_annotated  #229 (line in Coconut source)
async def _parse_request(o: T.Mapping[str, Value]) -> Either[str, AnyRequest]:  #229 (line in Coconut source)
    name = await field(o, "method", str)  #230 (line in Coconut source)
    found = await fieldMaybe(o, "id", Id)  #231 (line in Coconut source)
    params = o.get("params", Null())  #232 (line in Coconut source)
    return Right(maybe(  #233 (line in Coconut source)
        Notif(_parse_ver(o), name, params),  #234 (line in Coconut source)
        lambda id_: Request(_parse_ver(o), name, params, id_),  #235 (line in Coconut source)
        found))  #236 (line in Coconut source)



def methodOf(cls: T.Any) -> Method:  #240 (line in Coconut source)
    """What a type's requests are called: its __rpcMethod__, or its name, in lowercase to begin with."""  #241 (line in Coconut source)
    return (cls.__name__[:1].lower() + cls.__name__[1:] if (__coconut_none_coalesce_0__ := getattr(cls, "__rpcMethod__", None)) is None else __coconut_none_coalesce_0__)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(methodOf)  #240 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def requestMethod(x: T.Any) -> Method:  #245 (line in Coconut source)
    """
    requestMethod :: ToRequest q => q -> Method
    """  #248 (line in Coconut source)
    if (defines)(x, "__requestMethod__"):  #251 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__requestMethod__"))()  #250 (line in Coconut source)
    if (isinstance)(x, Value) or x == ():  #252 (line in Coconut source)
        return "json"  #252 (line in Coconut source)
    return _coconut_tail_call_of(methodOf)(type(x))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestMethod)  #245 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def requestIsNotif(x: T.Any) -> bool:  #257 (line in Coconut source)
    """
    requestIsNotif :: ToRequest q => q -> Bool
    """  #260 (line in Coconut source)
    if (defines)(x, "__requestIsNotif__"):  #263 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__requestIsNotif__"))()  #262 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(x, "__isNotif__", False)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestIsNotif)  #257 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def _params_of(x: T.Any) -> Value:  #268 (line in Coconut source)
    """A request's parameters, without saying which of a union's it is."""  #269 (line in Coconut source)
    return _coconut_tail_call_of(((lambda v: Null() if v == Object(frozendict()) else v)))((  #270 (line in Coconut source)
        _object([(name, getattr(x, name)) for name in x._fields])  #271 (line in Coconut source)
        if (hasattr)(x, "_fields") and  #272 (line in Coconut source)
        not (isinstance)(x, Value) and  #273 (line in Coconut source)
        not (defines)(x, "__toJSON__")  #274 (line in Coconut source)
        else toJSON(x)))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params_of)  #268 (line in Coconut source)


def buildRequest(ver: Ver, x: T.Any, id_: Id) -> AnyRequest:  #279 (line in Coconut source)
    """
    buildRequest :: (ToJSON q, ToRequest q) => Ver -> q -> Id -> Request
    """  #282 (line in Coconut source)
    return (  #283 (line in Coconut source)
        Notif(ver, requestMethod(x), _params_of(x))  #284 (line in Coconut source)
        if requestIsNotif(x)  #285 (line in Coconut source)
        else Request(ver, requestMethod(x), _params_of(x), id_))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildRequest)  #279 (line in Coconut source)


if TYPE_CHECKING:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def parseParams(tp: T.Any, name: Method) -> Maybe[_coconut.typing.Callable[[Value], Either[str, T.Any]]]:  #290 (line in Coconut source)
        """
    parseParams :: FromRequest q => Method -> Maybe (Value -> Parser q)
    """  #290 (line in Coconut source)

        return _parser_of(*type_parts(tp), tp, name)  #295 (line in Coconut source)


else:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    @_coconut_match_params('0 tp, name', {"tp": 'T.Any', "name": 'Method', "return": 'Maybe[_coconut.typing.Callable[[Value], Either[str, T.Any]]]'})  #290 (line in Coconut source)
    def parseParams(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)
        """
    parseParams :: FromRequest q => Method -> Maybe (Value -> Parser q)
    """  #290 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        if not _coconut_match_check_5:  #295 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #295 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #295 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_29  #295 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_30  #295 (line in Coconut source)
                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                    _coconut_match_check_5 = True  #295 (line in Coconut source)
            if _coconut_match_check_5:  #295 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #295 (line in Coconut source)
                name = _coconut_match_set_name_name  #295 (line in Coconut source)

                return _coconut_tail_call_of(_parser_of)(*type_parts(tp), tp, name)  #295 (line in Coconut source)



        if _coconut_match_check_5 is False:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def parseParams', _coconut_match_args, _coconut_match_kwargs)  #290 (line in Coconut source)




if TYPE_CHECKING:  #298 (line in Coconut source)
    @_coconut_tco  #298 (line in Coconut source)
    def _parser_of(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, name: Method) -> Maybe[_coconut.typing.Callable[[Value], Either[str, T.Any]]]:  #298 (line in Coconut source)

        _coconut_case_origin_0 = origin  #305 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__parseParams__"):  #310 (line in Coconut source)
            return method(_coconut_case_origin_0, "__parseParams__")(name, *args)  #311 (line in Coconut source)
        _coconut_case_item_0 = origin  #312 (line in Coconut source)
        if _coconut.bool():  #312 (line in Coconut source)
            return Just(Right)  #312 (line in Coconut source)
        _coconut_case_item_1 = origin  #313 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #313 (line in Coconut source)
        _coconut_case_item_2 = args  #313 (line in Coconut source)
        if _coconut.bool():  #313 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #313 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #313 (line in Coconut source)
            return Just(const(Right(())))  #313 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #314 (line in Coconut source)
        found = [  #315 (line in Coconut source)
            variant for variant in (lambda _coconut_x: ([_coconut_case_origin_1,] if _coconut_x is None else _coconut_x))(_union_variants(_coconut_case_origin_1))  #316 (line in Coconut source)
            if methodOf(variant) == name]  #317 (line in Coconut source)
        return Just(_coconut_partial(_read_params, found[0], args)) if found else nothing  #319 (line in Coconut source)


else:  #298 (line in Coconut source)
    @_coconut_tco  #298 (line in Coconut source)
    @_coconut_match_params('3 origin, args, tp, name', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "name": 'Method', "return": 'Maybe[_coconut.typing.Callable[[Value], Either[str, T.Any]]]'})  #298 (line in Coconut source)
    def _parser_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #298 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #298 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #298 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #298 (line in Coconut source)
        if not _coconut_match_check_6:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #305 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #305 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #305 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_31  #305 (line in Coconut source)
                if not _coconut_match_kwargs:  #305 (line in Coconut source)
                    _coconut_match_check_6 = True  #305 (line in Coconut source)
            if _coconut_match_check_6:  #305 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #305 (line in Coconut source)
                args = _coconut_match_set_name_args  #305 (line in Coconut source)
                name = _coconut_match_set_name_name  #305 (line in Coconut source)
                if (defines)(origin, "__parseParams__"):  #310 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseParams__"))(name, *args)  #311 (line in Coconut source)
                else:  #310 (line in Coconut source)
                    _coconut_match_check_6 = False  #305 (line in Coconut source)

        if not _coconut_match_check_6:  #312 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #312 (line in Coconut source)
            if _coconut_match_args_len == 4:  #312 (line in Coconut source)
                if _coconut_match_args[0] == Value:  #312 (line in Coconut source)
                    if not _coconut_match_kwargs:  #312 (line in Coconut source)
                        _coconut_match_check_6 = True  #312 (line in Coconut source)
            if _coconut_match_check_6:  #312 (line in Coconut source)

                return _coconut_tail_call_of(Just)(Right)  #312 (line in Coconut source)

        if not _coconut_match_check_6:  #313 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #313 (line in Coconut source)
            if _coconut_match_args_len == 4:  #313 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #313 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  #313 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 0):  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_6 = True  #313 (line in Coconut source)
            if _coconut_match_check_6:  #313 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #313 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (), _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #313 (line in Coconut source)

                return _coconut_tail_call_of(Just)(const(Right(())))  #313 (line in Coconut source)

        if not _coconut_match_check_6:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #314 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #314 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #314 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #314 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_33  #314 (line in Coconut source)
                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                    _coconut_match_check_6 = True  #314 (line in Coconut source)
            if _coconut_match_check_6:  #314 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #314 (line in Coconut source)
                args = _coconut_match_set_name_args  #314 (line in Coconut source)
                name = _coconut_match_set_name_name  #314 (line in Coconut source)

                found = [  #315 (line in Coconut source)
                    variant for variant in (lambda _coconut_x: ([origin,] if _coconut_x is None else _coconut_x))(_union_variants(origin))  #316 (line in Coconut source)
                    if methodOf(variant) == name]  #317 (line in Coconut source)
                if found:  #319 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(_coconut_partial(_read_params, found[0], args))  #319 (line in Coconut source)
                return nothing  #319 (line in Coconut source)



        if _coconut_match_check_6 is False:  #298 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parser_of', _coconut_match_args, _coconut_match_kwargs)  #298 (line in Coconut source)




@_coconut_tco  #322 (line in Coconut source)
def _read_params(cls: T.Any, args: T.Any, v: Value) -> Either[str, T.Any]:  #322 (line in Coconut source)
    return _coconut_tail_call_of(parseJSON)(cls[args] if args else cls, _named(cls, v))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_params)  #322 (line in Coconut source)


if TYPE_CHECKING:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def _named(cls: T.Any, v: Value) -> Value:  #326 (line in Coconut source)
        """A type's parameters by their names, if they were given in order."""  #326 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #329 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #329 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_1):  #329 (line in Coconut source)
            return Object(frozendict())  #329 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #330 (line in Coconut source)
            _coconut_case_cls_0 = cls  #330 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(v))[0]  #330 (line in Coconut source)
            if 0 < len(elems) <= len(_coconut_case_cls_0._fields):  #330 (line in Coconut source)
                return Object(frozendict(zip(_coconut_case_cls_0._fields, elems)))  #331 (line in Coconut source)
        if _coconut.isinstance(v, Array) and _coconut.bool():  #332 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Array)(v))[0]  #332 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #332 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 0  #332 (line in Coconut source)
            return Object(frozendict())  #332 (line in Coconut source)
        _coconut_case_v_1 = _coconut_sentinel  #333 (line in Coconut source)
        return _coconut_case_v_1  #333 (line in Coconut source)


else:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    @_coconut_match_params('0 cls, v', {"cls": 'T.Any', "v": 'Value', "return": 'Value'})  #326 (line in Coconut source)
    def _named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)
        """A type's parameters by their names, if they were given in order."""  #326 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #326 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
        if not TYPE_CHECKING:  #326 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_sentinel  #326 (line in Coconut source)
        if not _coconut_match_check_7:  #329 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("cls" not in _coconut_match_kwargs):  #329 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_match_args[0]  #329 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #329 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Null, 'Null', 0)  # type: _coconut_matched_fields  #329 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_7 = True  #329 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #329 (line in Coconut source)
                        _coconut_match_check_7 = None  #329 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_35, Null, 'Null', 0, ())  #329 (line in Coconut source)
            if _coconut_match_check_7:  #329 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #329 (line in Coconut source)

                return _coconut_tail_call_of(Object)(frozendict())  #329 (line in Coconut source)

        if not _coconut_match_check_7:  #330 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("cls" not in _coconut_match_kwargs):  #330 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_match_args[0]  #330 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #330 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_37, Array, 'Array', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #330 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_34[0]  #330 (line in Coconut source)
                        if not _coconut_match_kwargs:  #330 (line in Coconut source)
                            _coconut_match_check_7 = True  #330 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #330 (line in Coconut source)
                        _coconut_match_check_7 = None  #330 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_37, Array, 'Array', 1, ())  #330 (line in Coconut source)
            if _coconut_match_check_7:  #330 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #330 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #330 (line in Coconut source)
                if 0 < len(elems) <= len(cls._fields):  #330 (line in Coconut source)

                    return _coconut_tail_call_of(Object)(frozendict(zip(cls._fields, elems)))  #331 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    _coconut_match_check_7 = False  #330 (line in Coconut source)

        if not _coconut_match_check_7:  #332 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("cls" not in _coconut_match_kwargs):  #332 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_match_args[0]  #332 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #332 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_34 is _coconut_match_temp_38 or _coconut.isinstance(_coconut_match_temp_38, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array))):  #332 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, Array, 'Array', 1) if TYPE_CHECKING or _coconut_match_temp_34 is not _coconut_match_temp_38 else _coconut_match_temp_38  # type: _coconut_matched_fields  #332 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #332 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39[0]  #332 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 0):  #332 (line in Coconut source)
                            if not _coconut_match_kwargs:  #332 (line in Coconut source)
                                _coconut_match_check_7 = True  #332 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #332 (line in Coconut source)
                        _coconut_match_check_7 = None  #332 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_38, Array, 'Array', 1, ())  #332 (line in Coconut source)
            if _coconut_match_check_7:  #332 (line in Coconut source)
                cls = _coconut_match_set_name_cls  #332 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #332 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(cls, Array(()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)

                return _coconut_tail_call_of(Object)(frozendict())  #332 (line in Coconut source)

        if not _coconut_match_check_7:  #333 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #333 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_41  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_7 = True  #333 (line in Coconut source)
            if _coconut_match_check_7:  #333 (line in Coconut source)
                v = _coconut_match_set_name_v  #333 (line in Coconut source)

                return v  #333 (line in Coconut source)



        if not _coconut_match_check_7:  #326 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_3)  #326 (line in Coconut source)




_coconut_typevar_Q_0 = _coconut.typing.TypeVar("_coconut_typevar_Q_0", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def fromRequest(tp: TypeForm[_coconut_typevar_Q_0], req: AnyRequest) -> Either[AnyErrorObj, _coconut_typevar_Q_0]:  #336 (line in Coconut source)
    """
    fromRequest :: FromRequest q => Request -> Either ErrorObj q
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #340 (line in Coconut source)
        Left(errorMethod(req.getReqMethod)),  #341 (line in Coconut source)
        lambda parser: either(  #342 (line in Coconut source)
            _coconut_base_compose(_coconut_partial(errorParams, req.getReqParams), (Left, 0, False)), Right, parser(req.getReqParams)),  #343 (line in Coconut source)
        parseParams(tp, req.getReqMethod))  #345 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRequest)  #336 (line in Coconut source)


class _coconut_union_AnyResponse(_coconut.union_base):  #352 (line in Coconut source)
    """
    data Response
        = Response {getResVer :: Ver, getResult :: Value, getResId :: Id}
        | ResponseError {getResVer :: Ver, getError :: ErrorObj, getResId :: Id}
        | OrphanError {getResVer :: Ver, getError :: ErrorObj}
    -- an OrphanError is for something that couldn't be understood
    """  #359 (line in Coconut source)
    __slots__ = ()  #352 (line in Coconut source)
    if TYPE_CHECKING:  #352 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Response], _coconut.typing.Type[ResponseError], _coconut.typing.Type[OrphanError]], ...]]'  #352 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyResponse]]'  #352 (line in Coconut source)
    else:  #352 (line in Coconut source)
        _coconut_union_variants = ('Response', 'ResponseError', 'OrphanError')  #352 (line in Coconut source)

    if TYPE_CHECKING:  #365 (line in Coconut source)
        @_coconut_tco  #365 (line in Coconut source)
        def __toJSON__(self: AnyResponse) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #365 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #365 (line in Coconut source)
                if _coconut.isinstance(self, Response) or _coconut.isinstance(self, ResponseError) or _coconut.isinstance(self, OrphanError):  #365 (line in Coconut source)
                    pass  #365 (line in Coconut source)
                else:  #365 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #365 (line in Coconut source)
            if _coconut.isinstance(self, Response) and _coconut.isinstance(self.getResVer, V1) and _coconut.bool():  #367 (line in Coconut source)
                _coconut_case_result_0 = self.getResult  #367 (line in Coconut source)
                _coconut_case_id__0 = self.getResId  #367 (line in Coconut source)
                return _object([("id", _coconut_case_id__0), ("result", _coconut_case_result_0), ("error", None)])  #368 (line in Coconut source)
            if _coconut.isinstance(self, Response):  #369 (line in Coconut source)
                _coconut_case_ver_3 = _coconut_sentinel  #369 (line in Coconut source)
                _coconut_case_result_1 = self.getResult  #369 (line in Coconut source)
                _coconut_case_id__1 = self.getResId  #369 (line in Coconut source)
                return _object([*_versioned(_coconut_case_ver_3), ("id", _coconut_case_id__1), ("result", _coconut_case_result_1)])  #370 (line in Coconut source)
            if _coconut.isinstance(self, ResponseError):  #371 (line in Coconut source)
                _coconut_case_ver_4 = self.getResVer  #371 (line in Coconut source)
                _coconut_case_err_0 = self.getError  #371 (line in Coconut source)
                _coconut_case_id__2 = self.getResId  #371 (line in Coconut source)
                return _error_json(_coconut_case_ver_4, _coconut_case_err_0, _coconut_case_id__2)  #371 (line in Coconut source)
            if _coconut.isinstance(self, OrphanError):  #372 (line in Coconut source)
                _coconut_case_ver_5 = self.getResVer  #372 (line in Coconut source)
                _coconut_case_err_1 = self.getError  #372 (line in Coconut source)
                return _error_json(_coconut_case_ver_5, _coconut_case_err_1, None)  #372 (line in Coconut source)

            raise _coconut.NotImplementedError  #365 (line in Coconut source)
    else:  #365 (line in Coconut source)
        @_coconut_tco  #365 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Value'}, classdict=_coconut.locals())  #365 (line in Coconut source)
        def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #365 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #365 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #365 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #365 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #365 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #365 (line in Coconut source)
            if not _coconut_match_check_8:  #367 (line in Coconut source)
                if not TYPE_CHECKING:  #367 (line in Coconut source)
                    _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Response)) if _coconut_match_args_len == 1 else False  #367 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2:  #367 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #367 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_args[0]  #367 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_42, Response)):  #367 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is Response and _coconut.len(_coconut_match_temp_42) == 3 else _coconut_match_data_fields(_coconut_match_temp_42, Response, 'Response', 3)  #367 (line in Coconut source)
                            if _coconut_match_temp_43 is not None:  #367 (line in Coconut source)
                                _coconut_match_temp_44 = _coconut_match_temp_43[0]  #367 (line in Coconut source)
                                _coconut_match_set_name_result = _coconut_match_temp_43[1]  #367 (line in Coconut source)
                                _coconut_match_set_name_id_ = _coconut_match_temp_43[2]  #367 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_44, V1):  #367 (line in Coconut source)
                                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is V1 and _coconut.len(_coconut_match_temp_44) == 0 else _coconut_match_data_fields(_coconut_match_temp_44, V1, 'V1', 0)  #367 (line in Coconut source)
                                    if _coconut_match_temp_45 is not None:  #367 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #367 (line in Coconut source)
                                            _coconut_match_check_8 = True  #367 (line in Coconut source)
                    if _coconut_match_check_8:  #367 (line in Coconut source)
                        result = _coconut_match_set_name_result  #367 (line in Coconut source)
                        id_ = _coconut_match_set_name_id_  #367 (line in Coconut source)

                        return _coconut_tail_call_of(_object)([("id", id_), ("result", result), ("error", None)])  #368 (line in Coconut source)

            if not _coconut_match_check_8:  #369 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2:  #369 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #369 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_args[0]  #369 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_46, Response)):  #369 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Response and _coconut.len(_coconut_match_temp_46) == 3 else _coconut_match_data_fields(_coconut_match_temp_46, Response, 'Response', 3)  #369 (line in Coconut source)
                            if _coconut_match_temp_47 is not None:  #369 (line in Coconut source)
                                _coconut_match_set_name_ver = _coconut_match_temp_47[0]  #369 (line in Coconut source)
                                _coconut_match_set_name_result = _coconut_match_temp_47[1]  #369 (line in Coconut source)
                                _coconut_match_set_name_id_ = _coconut_match_temp_47[2]  #369 (line in Coconut source)
                                if not _coconut_match_kwargs:  #369 (line in Coconut source)
                                    _coconut_match_check_8 = True  #369 (line in Coconut source)
                    if _coconut_match_check_8:  #369 (line in Coconut source)
                        ver = _coconut_match_set_name_ver  #369 (line in Coconut source)
                        result = _coconut_match_set_name_result  #369 (line in Coconut source)
                        id_ = _coconut_match_set_name_id_  #369 (line in Coconut source)

                        return _coconut_tail_call_of(_object)([*_versioned(ver), ("id", id_), ("result", result)])  #370 (line in Coconut source)

            if not _coconut_match_check_8:  #371 (line in Coconut source)
                if _coconut_match_args_len == 1:  #371 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #371 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_48, ResponseError):  #371 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is ResponseError and _coconut.len(_coconut_match_temp_48) == 3 else _coconut_match_data_fields(_coconut_match_temp_48, ResponseError, 'ResponseError', 3)  #371 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #371 (line in Coconut source)
                            _coconut_match_set_name_ver = _coconut_match_temp_49[0]  #371 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_49[1]  #371 (line in Coconut source)
                            _coconut_match_set_name_id_ = _coconut_match_temp_49[2]  #371 (line in Coconut source)
                            if not _coconut_match_kwargs:  #371 (line in Coconut source)
                                _coconut_match_check_8 = True  #371 (line in Coconut source)
                if _coconut_match_check_8:  #371 (line in Coconut source)
                    ver = _coconut_match_set_name_ver  #371 (line in Coconut source)
                    err = _coconut_match_set_name_err  #371 (line in Coconut source)
                    id_ = _coconut_match_set_name_id_  #371 (line in Coconut source)

                    return _coconut_tail_call_of(_error_json)(ver, err, id_)  #371 (line in Coconut source)

            if not _coconut_match_check_8:  #372 (line in Coconut source)
                if _coconut_match_args_len == 1:  #372 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #372 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, OrphanError):  #372 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is OrphanError and _coconut.len(_coconut_match_temp_50) == 2 else _coconut_match_data_fields(_coconut_match_temp_50, OrphanError, 'OrphanError', 2)  #372 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #372 (line in Coconut source)
                            _coconut_match_set_name_ver = _coconut_match_temp_51[0]  #372 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_51[1]  #372 (line in Coconut source)
                            if not _coconut_match_kwargs:  #372 (line in Coconut source)
                                _coconut_match_check_8 = True  #372 (line in Coconut source)
                if _coconut_match_check_8:  #372 (line in Coconut source)
                    ver = _coconut_match_set_name_ver  #372 (line in Coconut source)
                    err = _coconut_match_set_name_err  #372 (line in Coconut source)

                    return _coconut_tail_call_of(_error_json)(ver, err, None)  #372 (line in Coconut source)


            if _coconut_match_check_8 is False:  #365 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #365 (line in Coconut source)




    @staticmethod  #374 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, AnyResponse]:  #375 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("response", _parse_response, v)  #376 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #352 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyResponse = _coconut.class_named(_coconut_py_str('AnyResponse'))(_coconut_union_AnyResponse)  #352 (line in Coconut source)
class Response(_coconut_union_AnyResponse, _coconut.NamedTuple("Response", [("getResVer", 'Ver'), ("getResult", 'Value'), ("getResId", 'Id')]), _coconut.union_variant):  #360 (line in Coconut source)
    __slots__ = ()  #360 (line in Coconut source)
    _coconut_is_data = True  #360 (line in Coconut source)
    __match_args__ = ('getResVer', 'getResult', 'getResId')  #360 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #360 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #360 (line in Coconut source)
    def __eq__(self, other):  #360 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #360 (line in Coconut source)
    def __hash__(self):  #360 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #360 (line in Coconut source)
    if not TYPE_CHECKING:  #360 (line in Coconut source)
        getResVer: Ver  #360 (line in Coconut source)
        getResult: Value  #360 (line in Coconut source)
        getResId: Id  #360 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #360 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #360 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #360 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #360 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #360 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getResVer, getResult, getResId,) = _coconut.data_field_getters(3)  #360 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #360 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getResVer', 'getResult', 'getResId'))  #360 (line in Coconut source)
class ResponseError(_coconut_union_AnyResponse, _coconut.NamedTuple("ResponseError", [("getResVer", 'Ver'), ("getError", 'AnyErrorObj'), ("getResId", 'Id')]), _coconut.union_variant):  #361 (line in Coconut source)
    __slots__ = ()  #361 (line in Coconut source)
    _coconut_is_data = True  #361 (line in Coconut source)
    __match_args__ = ('getResVer', 'getError', 'getResId')  #361 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #361 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #361 (line in Coconut source)
    def __eq__(self, other):  #361 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #361 (line in Coconut source)
    def __hash__(self):  #361 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #361 (line in Coconut source)
    if not TYPE_CHECKING:  #361 (line in Coconut source)
        getResVer: Ver  #361 (line in Coconut source)
        getError: AnyErrorObj  #361 (line in Coconut source)
        getResId: Id  #361 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #361 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #361 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #361 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #361 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #361 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getResVer, getError, getResId,) = _coconut.data_field_getters(3)  #361 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #361 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getResVer', 'getError', 'getResId'))  #361 (line in Coconut source)
class OrphanError(_coconut_union_AnyResponse, _coconut.NamedTuple("OrphanError", [("getResVer", 'Ver'), ("getError", 'AnyErrorObj')]), _coconut.union_variant):  #362 (line in Coconut source)
    __slots__ = ()  #362 (line in Coconut source)
    _coconut_is_data = True  #362 (line in Coconut source)
    __match_args__ = ('getResVer', 'getError')  #362 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #362 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #362 (line in Coconut source)
    def __eq__(self, other):  #362 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #362 (line in Coconut source)
    def __hash__(self):  #362 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #362 (line in Coconut source)
    if not TYPE_CHECKING:  #362 (line in Coconut source)
        getResVer: Ver  #362 (line in Coconut source)
        getError: AnyErrorObj  #362 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #362 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #362 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #362 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #362 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #362 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getResVer, getError,) = _coconut.data_field_getters(2)  #362 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #362 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getResVer', 'getError'))  #362 (line in Coconut source)

if TYPE_CHECKING:  #352 (line in Coconut source)
    AnyResponse: _coconut.typing.TypeAlias = Response | ResponseError | OrphanError  #352 (line in Coconut source)
else:  #352 (line in Coconut source)
    _coconut_union_AnyResponse.__union_variants__ = (Response, ResponseError, OrphanError)  #352 (line in Coconut source)
    _coconut_union_AnyResponse.__union__ = _coconut_union_AnyResponse  #352 (line in Coconut source)
    AnyResponse = _coconut_union_AnyResponse  #352 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def _error_json(ver: Ver, err: AnyErrorObj, id_: _coconut.typing.Optional[Id]) -> Value:  #379 (line in Coconut source)
    return _coconut_tail_call_of(_object)([  #379 (line in Coconut source)
        *_versioned(ver), ("id", id_), ("error", err),  #380 (line in Coconut source)
        *([("result", None),] if ver == V1() else [])])  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error_json)  #379 (line in Coconut source)


@do  #385 (line in Coconut source)
@_coconut_lazy_annotated  #386 (line in Coconut source)
async def _parse_response(o: T.Mapping[str, Value]) -> Either[str, AnyResponse]:  #386 (line in Coconut source)
    ver = _parse_ver(o)  #387 (line in Coconut source)
    id_ = await fieldMaybe(o, "id", Id)  #388 (line in Coconut source)
    result = o.get("result", Null())  #389 (line in Coconut source)
    problem = await (  #390 (line in Coconut source)
        fieldMaybe(o, "error", AnyErrorObj)  #391 (line in Coconut source)
        if ver == V2()  #392 (line in Coconut source)
        else field(o, "error", AnyErrorObj).__fmap__(Just) if result == Null()  #393 (line in Coconut source)
        else Right(nothing))  #394 (line in Coconut source)
    return _response(ver, id_, result, problem)  #396 (line in Coconut source)



if TYPE_CHECKING:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    def _response(ver: Ver, id_: Maybe[Id], result: Value, problem: Maybe[AnyErrorObj]) -> Either[str, AnyResponse]:  #399 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #408 (line in Coconut source)
        if _coconut.isinstance(id_, Just) and _coconut.isinstance(problem, Just):  #406 (line in Coconut source)
            _coconut_case_id__3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(id_))[0]  #406 (line in Coconut source)
            _coconut_case_err_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(problem))[0]  #406 (line in Coconut source)
            return Right(ResponseError(ver, _coconut_case_err_2, _coconut_case_id__3))  #406 (line in Coconut source)
        if _coconut.isinstance(problem, Just):  #407 (line in Coconut source)
            _coconut_case_err_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(problem))[0]  #407 (line in Coconut source)
            return Right(OrphanError(ver, _coconut_case_err_3))  #407 (line in Coconut source)
        if _coconut.isinstance(id_, Just):  #408 (line in Coconut source)
            _coconut_case_id__4 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(id_))[0]  #408 (line in Coconut source)
            return Right(Response(ver, result, _coconut_case_id__4))  #408 (line in Coconut source)
        return parseFail("a response without an id")  #409 (line in Coconut source)


else:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    @_coconut_match_params('4 ver, id_, result, problem', {"ver": 'Ver', "id_": 'Maybe[Id]', "result": 'Value', "problem": 'Maybe[AnyErrorObj]', "return": 'Either[str, AnyResponse]'})  #399 (line in Coconut source)
    def _response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #399 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #399 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #399 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #399 (line in Coconut source)
        if not TYPE_CHECKING:  #399 (line in Coconut source)
            _coconut_match_temp_52 = _coconut_match_temp_53 = _coconut_sentinel  #399 (line in Coconut source)
        if not _coconut_match_check_9:  #406 (line in Coconut source)
            if not TYPE_CHECKING:  #406 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 4 else False  #406 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #406 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("ver" not in _coconut_match_kwargs):  #406 (line in Coconut source)
                    _coconut_match_set_name_ver = _coconut_match_args[0]  #406 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1]  #406 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[3]  #406 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_54, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_55, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #406 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_54, Just, 'Just', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_55, Just, 'Just', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                        if (_coconut_match_temp_53 is not None) and (_coconut_match_temp_52 is not None):  #406 (line in Coconut source)
                            _coconut_match_set_name_id_ = _coconut_match_temp_53[0]  #406 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_52[0]  #406 (line in Coconut source)
                            if not _coconut_match_kwargs:  #406 (line in Coconut source)
                                _coconut_match_check_9 = True  #406 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #406 (line in Coconut source)
                            _coconut_match_check_9 = None  #406 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_54, Just, 'Just', 1, ())  #406 (line in Coconut source)
                if _coconut_match_check_9:  #406 (line in Coconut source)
                    ver = _coconut_match_set_name_ver  #406 (line in Coconut source)
                    id_ = _coconut_match_set_name_id_  #406 (line in Coconut source)
                    err = _coconut_match_set_name_err  #406 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(ResponseError(ver, err, id_))  #406 (line in Coconut source)

        if not _coconut_match_check_9:  #407 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("ver" not in _coconut_match_kwargs):  #407 (line in Coconut source)
                _coconut_match_set_name_ver = _coconut_match_args[0]  #407 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3]  #407 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_52 is _coconut_match_temp_56 or _coconut.isinstance(_coconut_match_temp_56, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #407 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_52 is not _coconut_match_temp_56 else _coconut_match_temp_56  # type: _coconut_matched_fields  #407 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #407 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_57[0]  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_9 = True  #407 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #407 (line in Coconut source)
                        _coconut_match_check_9 = None  #407 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_56, Just, 'Just', 1, ())  #407 (line in Coconut source)
            if _coconut_match_check_9:  #407 (line in Coconut source)
                ver = _coconut_match_set_name_ver  #407 (line in Coconut source)
                err = _coconut_match_set_name_err  #407 (line in Coconut source)

                return _coconut_tail_call_of(Right)(OrphanError(ver, err))  #407 (line in Coconut source)

        if not _coconut_match_check_9:  #408 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #408 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("ver" not in _coconut_match_kwargs) and ("result" not in _coconut_match_kwargs):  #408 (line in Coconut source)
                    _coconut_match_set_name_ver = _coconut_match_args[0]  #408 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1]  #408 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[2]  #408 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_58, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #408 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_53 is not _coconut_match_temp_58 else _coconut_match_temp_58  # type: _coconut_matched_fields  #408 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #408 (line in Coconut source)
                            _coconut_match_set_name_id_ = _coconut_match_temp_59[0]  #408 (line in Coconut source)
                            if not _coconut_match_kwargs:  #408 (line in Coconut source)
                                _coconut_match_check_9 = True  #408 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #408 (line in Coconut source)
                            _coconut_match_check_9 = None  #408 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_58, Just, 'Just', 1, ())  #408 (line in Coconut source)
                if _coconut_match_check_9:  #408 (line in Coconut source)
                    ver = _coconut_match_set_name_ver  #408 (line in Coconut source)
                    id_ = _coconut_match_set_name_id_  #408 (line in Coconut source)
                    result = _coconut_match_set_name_result  #408 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(Response(ver, result, id_))  #408 (line in Coconut source)

        if not _coconut_match_check_9:  #409 (line in Coconut source)
            if _coconut_match_args_len == 4:  #409 (line in Coconut source)
                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                    _coconut_match_check_9 = True  #409 (line in Coconut source)
            if _coconut_match_check_9:  #409 (line in Coconut source)

                return _coconut_tail_call_of(parseFail)("a response without an id")  #409 (line in Coconut source)



        if not _coconut_match_check_9:  #399 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _response', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_4)  #399 (line in Coconut source)




_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #412 (line in Coconut source)

@_coconut_tco  #417 (line in Coconut source)
def fromResponse(tp: TypeForm[_coconut_typevar_R_0], name: Method, res: AnyResponse) -> Maybe[_coconut_typevar_R_0]:  #412 (line in Coconut source)
    """
    fromResponse :: FromResponse r => Method -> Response -> Maybe r
    -- by the JSON of the type, or for one that depends on the method, a static
    --  __parseResult__(method) that gives a Maybe of a parser
    """  #417 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #424 (line in Coconut source)
    _coconut_where_parser_0 = (  #425 (line in Coconut source)
        method(_coconut_where_origin_0, "__parseResult__")  #426 (line in Coconut source)
        if (defines)(_coconut_where_origin_0, "__parseResult__")  #427 (line in Coconut source)
        else const(Just(_coconut_partial(parseJSON, tp))))  #428 (line in Coconut source)


    #: type Respond q m r = q -> m (Either ErrorObj r)
    if not (_coconut.isinstance)(res, Response):  #419 (line in Coconut source)
        return nothing  #419 (line in Coconut source)
    return _coconut_tail_call_of(_coconut_where_parser_0(name).__bind__)(  #420 (line in Coconut source)
            lambda parse: either(const(nothing), Just, parse(res.getResult)))  #421 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromResponse)  #412 (line in Coconut source)


_coconut_typevar_Q_1 = _coconut.typing.TypeVar("_coconut_typevar_Q_1", infer_variance=True)  #433 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #433 (line in Coconut source)
if TYPE_CHECKING:  #433 (line in Coconut source)
    Respond = _coconut.TypeAliasType("Respond", '_coconut.typing.Callable[[_coconut_typevar_Q_1], T.Any]', type_params=(_coconut_typevar_Q_1, _coconut_typevar_R_1,))  # type: _coconut.typing.TypeAlias  #433 (line in Coconut source)
else:  #433 (line in Coconut source)
    Respond = _coconut_type_alias('Respond', '_coconut.typing.Callable[[_coconut_typevar_Q_1], T.Any]', _coconut.globals(), None, None, (_coconut_typevar_Q_1, _coconut_typevar_R_1,))  #433 (line in Coconut source)



@_coconut_tco  #436 (line in Coconut source)
def buildResponse(tp: T.Any, respond: _coconut.typing.Callable[[T.Any], T.Any], req: AnyRequest) -> T.Any:  #436 (line in Coconut source)
    """
    buildResponse :: (Monad m, FromRequest q, ToJSON r) => Respond q m r -> Request -> m (Maybe Response)
    -- what to answer a request with, by a function from a tp to an action that
    --  results in an Either of an ErrorObj and the result. (Haskell doesn't run
    --  it for a Notif; here, it's run, but there's nothing to answer with.)
    """  #442 (line in Coconut source)
    @_coconut_tco  #443 (line in Coconut source)
    def _coconut_where_answer_0(make: _coconut.typing.Callable[[Ver, Id], AnyResponse]) -> Maybe[AnyResponse]:  #443 (line in Coconut source)
        if (_coconut.isinstance)(req, Request):  #453 (line in Coconut source)
            return _coconut_tail_call_of(Just)(make(req.getReqVer, req.getReqId))  #452 (line in Coconut source)
        return nothing  #454 (line in Coconut source)


    # Batches, and messages of any kind:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_answer_0, None, lambda: {"_coconut": lambda: _coconut, "Ver": lambda: Ver, "Id": lambda: Id, "AnyResponse": lambda: AnyResponse, "Maybe": lambda: Maybe})  #451 (line in Coconut source)


    return _coconut_tail_call_of(either)(  #443 (line in Coconut source)
        lambda err: pure(_coconut_where_answer_0(_coconut_complex_partial(ResponseError, {1: err}, 3, ()))),  #444 (line in Coconut source)
        lambda x: respond(x).__fmap__(_coconut_lambda_partial(either,  #445 (line in Coconut source)
            lambda err: _coconut_where_answer_0(_coconut_complex_partial(ResponseError, {1: err}, 3, ())),  #446 (line in Coconut source)
            lambda r: _coconut_where_answer_0(_coconut_complex_partial(Response, {1: toJSON(r)}, 3, ())))),  #447 (line in Coconut source)
        fromRequest(tp, req))  #449 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildResponse)  #436 (line in Coconut source)


class _coconut_union_AnyBatchRequest(_coconut.union_base):  #461 (line in Coconut source)
    """
    data BatchRequest
        = BatchRequest {getBatchRequest :: [Request]}
        | SingleRequest {getSingleRequest :: Request}
    """  #466 (line in Coconut source)
    __slots__ = ()  #461 (line in Coconut source)
    if TYPE_CHECKING:  #461 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BatchRequest], _coconut.typing.Type[SingleRequest]], ...]]'  #461 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyBatchRequest]]'  #461 (line in Coconut source)
    else:  #461 (line in Coconut source)
        _coconut_union_variants = ('BatchRequest', 'SingleRequest')  #461 (line in Coconut source)

    @_coconut_tco  #471 (line in Coconut source)
    def __toJSON__(self: AnyBatchRequest) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #471 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(self[0])  #471 (line in Coconut source)


    @staticmethod  #473 (line in Coconut source)
    @_coconut_tco  #474 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, AnyBatchRequest]:  #474 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[AnyRequest]  #476 (line in Coconut source)
        if (isinstance)(v, Array):  #476 (line in Coconut source)
            return _coconut_tail_call_of(parseJSON(_coconut.Annotated['_coconut.typing.Sequence[AnyRequest]', _coconut_type_expr_0], v).__fmap__)(BatchRequest)  #475 (line in Coconut source)
        return _coconut_tail_call_of(parseJSON(AnyRequest, v).__fmap__)(SingleRequest)  #477 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #461 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyBatchRequest = _coconut.class_named(_coconut_py_str('AnyBatchRequest'))(_coconut_union_AnyBatchRequest)  #461 (line in Coconut source)
class BatchRequest(_coconut_union_AnyBatchRequest, _coconut.NamedTuple("BatchRequest", [("getBatchRequest", '_coconut.typing.Sequence[AnyRequest]')]), _coconut.union_variant):  #467 (line in Coconut source)
    __slots__ = ()  #467 (line in Coconut source)
    _coconut_is_data = True  #467 (line in Coconut source)
    __match_args__ = ('getBatchRequest',)  #467 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #467 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #467 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #467 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #467 (line in Coconut source)
    def __eq__(self, other):  #467 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #467 (line in Coconut source)
    def __hash__(self):  #467 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #467 (line in Coconut source)
    if not TYPE_CHECKING:  #467 (line in Coconut source)
        getBatchRequest: _coconut.typing.Sequence[AnyRequest]  #467 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #467 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #467 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #467 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #467 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #467 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBatchRequest,) = _coconut.data_field_getters(1)  #467 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #467 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBatchRequest',))  #467 (line in Coconut source)
class SingleRequest(_coconut_union_AnyBatchRequest, _coconut.NamedTuple("SingleRequest", [("getSingleRequest", 'AnyRequest')]), _coconut.union_variant):  #468 (line in Coconut source)
    __slots__ = ()  #468 (line in Coconut source)
    _coconut_is_data = True  #468 (line in Coconut source)
    __match_args__ = ('getSingleRequest',)  #468 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #468 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #468 (line in Coconut source)
    def __eq__(self, other):  #468 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #468 (line in Coconut source)
    def __hash__(self):  #468 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #468 (line in Coconut source)
    if not TYPE_CHECKING:  #468 (line in Coconut source)
        getSingleRequest: AnyRequest  #468 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #468 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #468 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #468 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #468 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #468 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSingleRequest,) = _coconut.data_field_getters(1)  #468 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #468 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSingleRequest',))  #468 (line in Coconut source)

if TYPE_CHECKING:  #461 (line in Coconut source)
    AnyBatchRequest: _coconut.typing.TypeAlias = BatchRequest | SingleRequest  #461 (line in Coconut source)
else:  #461 (line in Coconut source)
    _coconut_union_AnyBatchRequest.__union_variants__ = (BatchRequest, SingleRequest)  #461 (line in Coconut source)
    _coconut_union_AnyBatchRequest.__union__ = _coconut_union_AnyBatchRequest  #461 (line in Coconut source)
    AnyBatchRequest = _coconut_union_AnyBatchRequest  #461 (line in Coconut source)

class _coconut_union_AnyBatchResponse(_coconut.union_base):  #481 (line in Coconut source)
    """
    data BatchResponse
        = BatchResponse {getBatchResponse :: [Response]}
        | SingleResponse {getSingleResponse :: Response}
    """  #486 (line in Coconut source)
    __slots__ = ()  #481 (line in Coconut source)
    if TYPE_CHECKING:  #481 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BatchResponse], _coconut.typing.Type[SingleResponse]], ...]]'  #481 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyBatchResponse]]'  #481 (line in Coconut source)
    else:  #481 (line in Coconut source)
        _coconut_union_variants = ('BatchResponse', 'SingleResponse')  #481 (line in Coconut source)

    @_coconut_tco  #491 (line in Coconut source)
    def __toJSON__(self: AnyBatchResponse) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #491 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(self[0])  #491 (line in Coconut source)


    @staticmethod  #493 (line in Coconut source)
    @_coconut_tco  #494 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, AnyBatchResponse]:  #494 (line in Coconut source)
        _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[AnyResponse]  #496 (line in Coconut source)
        if (isinstance)(v, Array):  #496 (line in Coconut source)
            return _coconut_tail_call_of(parseJSON(_coconut.Annotated['_coconut.typing.Sequence[AnyResponse]', _coconut_type_expr_1], v).__fmap__)(BatchResponse)  #495 (line in Coconut source)
        return _coconut_tail_call_of(parseJSON(AnyResponse, v).__fmap__)(SingleResponse)  #497 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #481 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyBatchResponse = _coconut.class_named(_coconut_py_str('AnyBatchResponse'))(_coconut_union_AnyBatchResponse)  #481 (line in Coconut source)
class BatchResponse(_coconut_union_AnyBatchResponse, _coconut.NamedTuple("BatchResponse", [("getBatchResponse", '_coconut.typing.Sequence[AnyResponse]')]), _coconut.union_variant):  #487 (line in Coconut source)
    __slots__ = ()  #487 (line in Coconut source)
    _coconut_is_data = True  #487 (line in Coconut source)
    __match_args__ = ('getBatchResponse',)  #487 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #487 (line in Coconut source)
    def __eq__(self, other):  #487 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #487 (line in Coconut source)
    def __hash__(self):  #487 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #487 (line in Coconut source)
    if not TYPE_CHECKING:  #487 (line in Coconut source)
        getBatchResponse: _coconut.typing.Sequence[AnyResponse]  #487 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #487 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #487 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #487 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #487 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #487 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBatchResponse,) = _coconut.data_field_getters(1)  #487 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #487 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBatchResponse',))  #487 (line in Coconut source)
class SingleResponse(_coconut_union_AnyBatchResponse, _coconut.NamedTuple("SingleResponse", [("getSingleResponse", 'AnyResponse')]), _coconut.union_variant):  #488 (line in Coconut source)
    __slots__ = ()  #488 (line in Coconut source)
    _coconut_is_data = True  #488 (line in Coconut source)
    __match_args__ = ('getSingleResponse',)  #488 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #488 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #488 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #488 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #488 (line in Coconut source)
    def __eq__(self, other):  #488 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #488 (line in Coconut source)
    def __hash__(self):  #488 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #488 (line in Coconut source)
    if not TYPE_CHECKING:  #488 (line in Coconut source)
        getSingleResponse: AnyResponse  #488 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #488 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #488 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #488 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #488 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #488 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSingleResponse,) = _coconut.data_field_getters(1)  #488 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #488 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSingleResponse',))  #488 (line in Coconut source)

if TYPE_CHECKING:  #481 (line in Coconut source)
    AnyBatchResponse: _coconut.typing.TypeAlias = BatchResponse | SingleResponse  #481 (line in Coconut source)
else:  #481 (line in Coconut source)
    _coconut_union_AnyBatchResponse.__union_variants__ = (BatchResponse, SingleResponse)  #481 (line in Coconut source)
    _coconut_union_AnyBatchResponse.__union__ = _coconut_union_AnyBatchResponse  #481 (line in Coconut source)
    AnyBatchResponse = _coconut_union_AnyBatchResponse  #481 (line in Coconut source)

class _coconut_union_Message(_coconut.union_base):  #501 (line in Coconut source)
    """
    data Message
        = MsgRequest {getMsgRequest :: Request}
        | MsgResponse {getMsgResponse :: Response}
        | MsgBatch {getBatch :: [Message]}
    """  #507 (line in Coconut source)
    __slots__ = ()  #501 (line in Coconut source)
    if TYPE_CHECKING:  #501 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MsgRequest], _coconut.typing.Type[MsgResponse], _coconut.typing.Type[MsgBatch]], ...]]'  #501 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Message]]'  #501 (line in Coconut source)
    else:  #501 (line in Coconut source)
        _coconut_union_variants = ('MsgRequest', 'MsgResponse', 'MsgBatch')  #501 (line in Coconut source)

    @_coconut_tco  #513 (line in Coconut source)
    def __toJSON__(self: Message) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #513 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(self[0])  #513 (line in Coconut source)


    @staticmethod  #515 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, Message]:  #516 (line in Coconut source)
        _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Message]  #517 (line in Coconut source)
        if (isinstance)(v, Array):  #518 (line in Coconut source)
            return _coconut_tail_call_of(parseJSON(_coconut.Annotated['_coconut.typing.Sequence[Message]', _coconut_type_expr_2], v).__fmap__)(MsgBatch)  #517 (line in Coconut source)
        return _coconut_tail_call_of(parseJSON(AnyRequest, v)  #519 (line in Coconut source)
            .__fmap__(MsgRequest)  #520 (line in Coconut source)
            .__alt__)(parseJSON(AnyResponse, v).__fmap__(MsgResponse))  #521 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #501 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Message = _coconut.class_named(_coconut_py_str('Message'))(_coconut_union_Message)  #501 (line in Coconut source)
class MsgRequest(_coconut_union_Message, _coconut.NamedTuple("MsgRequest", [("getMsgRequest", 'AnyRequest')]), _coconut.union_variant):  #508 (line in Coconut source)
    __slots__ = ()  #508 (line in Coconut source)
    _coconut_is_data = True  #508 (line in Coconut source)
    __match_args__ = ('getMsgRequest',)  #508 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #508 (line in Coconut source)
    def __eq__(self, other):  #508 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #508 (line in Coconut source)
    def __hash__(self):  #508 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #508 (line in Coconut source)
    if not TYPE_CHECKING:  #508 (line in Coconut source)
        getMsgRequest: AnyRequest  #508 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #508 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #508 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #508 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #508 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #508 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMsgRequest,) = _coconut.data_field_getters(1)  #508 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #508 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMsgRequest',))  #508 (line in Coconut source)
class MsgResponse(_coconut_union_Message, _coconut.NamedTuple("MsgResponse", [("getMsgResponse", 'AnyResponse')]), _coconut.union_variant):  #509 (line in Coconut source)
    __slots__ = ()  #509 (line in Coconut source)
    _coconut_is_data = True  #509 (line in Coconut source)
    __match_args__ = ('getMsgResponse',)  #509 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #509 (line in Coconut source)
    def __eq__(self, other):  #509 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #509 (line in Coconut source)
    def __hash__(self):  #509 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #509 (line in Coconut source)
    if not TYPE_CHECKING:  #509 (line in Coconut source)
        getMsgResponse: AnyResponse  #509 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #509 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #509 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #509 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #509 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #509 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMsgResponse,) = _coconut.data_field_getters(1)  #509 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #509 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMsgResponse',))  #509 (line in Coconut source)
class MsgBatch(_coconut_union_Message, _coconut.NamedTuple("MsgBatch", [("getBatch", '_coconut.typing.Sequence[Message]')]), _coconut.union_variant):  #510 (line in Coconut source)
    __slots__ = ()  #510 (line in Coconut source)
    _coconut_is_data = True  #510 (line in Coconut source)
    __match_args__ = ('getBatch',)  #510 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #510 (line in Coconut source)
    def __eq__(self, other):  #510 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #510 (line in Coconut source)
    def __hash__(self):  #510 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #510 (line in Coconut source)
    if not TYPE_CHECKING:  #510 (line in Coconut source)
        getBatch: _coconut.typing.Sequence[Message]  #510 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #510 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #510 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #510 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #510 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #510 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBatch,) = _coconut.data_field_getters(1)  #510 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #510 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBatch',))  #510 (line in Coconut source)

if TYPE_CHECKING:  #501 (line in Coconut source)
    Message: _coconut.typing.TypeAlias = MsgRequest | MsgResponse | MsgBatch  #501 (line in Coconut source)
else:  #501 (line in Coconut source)
    _coconut_union_Message.__union_variants__ = (MsgRequest, MsgResponse, MsgBatch)  #501 (line in Coconut source)
    _coconut_union_Message.__union__ = _coconut_union_Message  #501 (line in Coconut source)
    Message = _coconut_union_Message  #501 (line in Coconut source)

__all__ = [  #525 (line in Coconut source)
    "AnyBatchRequest",  #526 (line in Coconut source)
    "AnyBatchResponse",  #527 (line in Coconut source)
    "AnyErrorObj",  #528 (line in Coconut source)
    "AnyRequest",  #529 (line in Coconut source)
    "AnyResponse",  #530 (line in Coconut source)
    "BatchRequest",  #531 (line in Coconut source)
    "BatchResponse",  #532 (line in Coconut source)
    "buildRequest",  #533 (line in Coconut source)
    "buildResponse",  #534 (line in Coconut source)
    "errorId",  #535 (line in Coconut source)
    "errorInvalid",  #536 (line in Coconut source)
    "errorMethod",  #537 (line in Coconut source)
    "ErrorObj",  #538 (line in Coconut source)
    "errorParams",  #539 (line in Coconut source)
    "errorParse",  #540 (line in Coconut source)
    "ErrorVal",  #541 (line in Coconut source)
    "fromError",  #542 (line in Coconut source)
    "fromId",  #543 (line in Coconut source)
    "fromRequest",  #544 (line in Coconut source)
    "fromResponse",  #545 (line in Coconut source)
    "Id",  #546 (line in Coconut source)
    "IdInt",  #547 (line in Coconut source)
    "IdTxt",  #548 (line in Coconut source)
    "Message",  #549 (line in Coconut source)
    "Method",  #550 (line in Coconut source)
    "methodOf",  #551 (line in Coconut source)
    "MsgBatch",  #552 (line in Coconut source)
    "MsgRequest",  #553 (line in Coconut source)
    "MsgResponse",  #554 (line in Coconut source)
    "Notif",  #555 (line in Coconut source)
    "OrphanError",  #556 (line in Coconut source)
    "parseParams",  #557 (line in Coconut source)
    "Request",  #558 (line in Coconut source)
    "requestIsNotif",  #559 (line in Coconut source)
    "requestMethod",  #560 (line in Coconut source)
    "Respond",  #561 (line in Coconut source)
    "Response",  #562 (line in Coconut source)
    "ResponseError",  #563 (line in Coconut source)
    "SingleRequest",  #564 (line in Coconut source)
    "SingleResponse",  #565 (line in Coconut source)
    "V1",  #566 (line in Coconut source)
    "V2",  #567 (line in Coconut source)
    "Ver"]  #568 (line in Coconut source)

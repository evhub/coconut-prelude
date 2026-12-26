#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2ee6713d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/OpenApi/SchemaOptions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.OpenApi.SchemaOptions: how a type's schema is made from its fields, which
should be how it's converted to JSON. (Data.Aeson.TH's deriveJSON does both.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

import prelude.Data.Aeson as _A  #8 (line in Coconut source)
from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import instance  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.Data.Aeson import defaultTaggedObject  #10 (line in Coconut source)
from prelude.Data.Aeson import SumEncoding  #10 (line in Coconut source)


class SchemaOptions(_coconut.NamedTuple("SchemaOptions", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]'), ("constructorTagModifier", '_coconut.typing.Callable[[str], str]'), ("datatypeNameModifier", '_coconut.typing.Callable[[str], str]'), ("allNullaryToStringTag", 'bool'), ("unwrapUnaryRecords", 'bool'), ("sumEncoding", 'SumEncoding')])):  #13 (line in Coconut source)
    """
    data SchemaOptions = SchemaOptions {fieldLabelModifier :: String -> String, constructorTagModifier :: String -> String, datatypeNameModifier :: String -> String, allNullaryToStringTag :: Bool, unwrapUnaryRecords :: Bool, sumEncoding :: SumEncoding}
    """  #23 (line in Coconut source)


    #: defaultSchemaOptions :: SchemaOptions
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier', 'constructorTagModifier', 'datatypeNameModifier', 'allNullaryToStringTag', 'unwrapUnaryRecords', 'sumEncoding')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #13 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]  #13 (line in Coconut source)
        datatypeNameModifier: _coconut.typing.Callable[[str], str]  #13 (line in Coconut source)
        allNullaryToStringTag: bool  #13 (line in Coconut source)
        unwrapUnaryRecords: bool  #13 (line in Coconut source)
        sumEncoding: SumEncoding  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier, constructorTagModifier, datatypeNameModifier, allNullaryToStringTag, unwrapUnaryRecords, sumEncoding,) = _coconut.data_field_getters(6)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    def __new__(cls,  #13 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident,  #14 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]=ident,  #15 (line in Coconut source)
        datatypeNameModifier: _coconut.typing.Callable[[str], str]=ident,  #16 (line in Coconut source)
        allNullaryToStringTag: bool=True,  #17 (line in Coconut source)
        unwrapUnaryRecords: bool=False,  #18 (line in Coconut source)
        sumEncoding: SumEncoding=defaultTaggedObject):  #19 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier, constructorTagModifier, datatypeNameModifier, allNullaryToStringTag, unwrapUnaryRecords, sumEncoding))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #13 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0], "constructorTagModifier": __new__.__defaults__[1], "datatypeNameModifier": __new__.__defaults__[2], "allNullaryToStringTag": __new__.__defaults__[3], "unwrapUnaryRecords": __new__.__defaults__[4], "sumEncoding": __new__.__defaults__[5]}  #13 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier', 'constructorTagModifier', 'datatypeNameModifier', 'allNullaryToStringTag', 'unwrapUnaryRecords', 'sumEncoding'))  #13 (line in Coconut source)

defaultSchemaOptions: SchemaOptions = SchemaOptions()  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)


def fromAesonOptions(opts: _A.Options) -> SchemaOptions:  #30 (line in Coconut source)
    """
    fromAesonOptions :: Options -> SchemaOptions
    """  #33 (line in Coconut source)
    return SchemaOptions(**{  #34 (line in Coconut source)
            name: getattr(opts, name)  #36 (line in Coconut source)
            for name in SchemaOptions._fields  #37 (line in Coconut source)
            if (hasattr)(opts, name)})  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAesonOptions)  #30 (line in Coconut source)


def deriveSchema(opts: SchemaOptions) -> T.Any:  #43 (line in Coconut source)
    """
    Makes a type's schema as opts say, as a decorator for it:

        @deriveSchema(defaultSchemaOptions._replace(datatypeNameModifier=.lower()))
        data Person(name: str)

    in place of
        instance ToSchema Person where declareNamedSchema = genericDeclareNamedSchema opts
        instance ToParamSchema Person where toParamSchema = genericToParamSchema opts
    """  #53 (line in Coconut source)
    return lambda tp: _derive(opts, tp)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveSchema)  #43 (line in Coconut source)


def _derive(opts: SchemaOptions, tp: T.Any) -> T.Any:  #57 (line in Coconut source)
    @instance(tp)  #58 (line in Coconut source)
    class _Derived():  #59 (line in Coconut source)
        @staticmethod  #60 (line in Coconut source)
        def __schemaOptions__() -> SchemaOptions:  #61 (line in Coconut source)
            return opts  #61 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"SchemaOptions": lambda: SchemaOptions})  #61 (line in Coconut source)

    return tp  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive)  #57 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def optionsOf(tp: T.Any) -> SchemaOptions:  #66 (line in Coconut source)
        """The options that a type was derived with."""  #66 (line in Coconut source)

        _coconut_case_tp_0 = tp  #69 (line in Coconut source)
        if (defines)(_coconut_case_tp_0, "__schemaOptions__"):  #69 (line in Coconut source)
            return method(_coconut_case_tp_0, "__schemaOptions__")()  #69 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #70 (line in Coconut source)
        if (defines)(_coconut_case_tp_1, "__jsonOptions__"):  #70 (line in Coconut source)
            return fromAesonOptions(  #70 (line in Coconut source)
                method(_coconut_case_tp_1, "__jsonOptions__")())  #71 (line in Coconut source)
        return defaultSchemaOptions  #73 (line in Coconut source)


else:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'SchemaOptions'})  #66 (line in Coconut source)
    def optionsOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)
        """The options that a type was derived with."""  #66 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #66 (line in Coconut source)
        if not _coconut_match_check_0:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #69 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #69 (line in Coconut source)
                if (defines)(tp, "__schemaOptions__"):  #69 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__schemaOptions__"))()  #69 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    _coconut_match_check_0 = False  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #70 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_1  #70 (line in Coconut source)
                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                    _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #70 (line in Coconut source)
                if (defines)(tp, "__jsonOptions__"):  #70 (line in Coconut source)

                    return _coconut_tail_call_of(fromAesonOptions)(  #70 (line in Coconut source)
                        method(tp, "__jsonOptions__")())  #71 (line in Coconut source)
                else:  #70 (line in Coconut source)
                    _coconut_match_check_0 = False  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)

                return defaultSchemaOptions  #73 (line in Coconut source)



        if _coconut_match_check_0 is False:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def optionsOf', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




__all__ = ["SchemaOptions", "defaultSchemaOptions", "fromAesonOptions", "deriveSchema"]  #76 (line in Coconut source)

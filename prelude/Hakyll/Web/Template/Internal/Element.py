#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd0c9219f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Hakyll/Web/Template/Internal/Element.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Web.Template.Internal.Element (the hakyll package): what templates
consist of, and parsing them.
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

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Hakyll.Core.Util.Parser import metadataKey  #12 (line in Coconut source)
from prelude.Text.Parsec import anyChar  #13 (line in Coconut source)
from prelude.Text.Parsec import choice  #13 (line in Coconut source)
from prelude.Text.Parsec import eof  #13 (line in Coconut source)
from prelude.Text.Parsec import many  #13 (line in Coconut source)
from prelude.Text.Parsec import many1  #13 (line in Coconut source)
from prelude.Text.Parsec import optionMaybe  #13 (line in Coconut source)
from prelude.Text.Parsec import parse  #13 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #13 (line in Coconut source)
from prelude.Text.Parsec import sepBy  #13 (line in Coconut source)
from prelude.Text.Parsec import try_  #13 (line in Coconut source)
from prelude.Text.Parsec.Char import char  #25 (line in Coconut source)
from prelude.Text.Parsec.Char import noneOf  #25 (line in Coconut source)
from prelude.Text.Parsec.Char import spaces  #25 (line in Coconut source)
from prelude.Text.Parsec.Char import string  #25 (line in Coconut source)

#: type TemplateKey = String
if TYPE_CHECKING:  #28 (line in Coconut source)
    TemplateKey = _coconut.TypeAliasType("TemplateKey", 'str')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    TemplateKey = _coconut_type_alias('TemplateKey', 'str', _coconut.globals())  #28 (line in Coconut source)



class _coconut_union_TemplateExpr(_coconut.union_base):  #31 (line in Coconut source)
    """
    data TemplateExpr = Ident TemplateKey | Call TemplateKey [TemplateExpr] | StringLiteral String
    """  #34 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Ident], _coconut.typing.Type[Call], _coconut.typing.Type[StringLiteral]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TemplateExpr]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('Ident', 'Call', 'StringLiteral')  #31 (line in Coconut source)

    if TYPE_CHECKING:  #40 (line in Coconut source)
        @_coconut_tco  #40 (line in Coconut source)
        def __show__(self: TemplateExpr) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #40 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #40 (line in Coconut source)
                if _coconut.isinstance(self, Ident) or _coconut.isinstance(self, Call) or _coconut.isinstance(self, StringLiteral):  #40 (line in Coconut source)
                    pass  #40 (line in Coconut source)
                else:  #40 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #40 (line in Coconut source)
            if _coconut.isinstance(self, Ident):  #42 (line in Coconut source)
                _coconut_case_key_0 = self.key  #42 (line in Coconut source)
                return _coconut_case_key_0  #42 (line in Coconut source)
            if _coconut.isinstance(self, Call):  #43 (line in Coconut source)
                _coconut_case_key_1 = self.key  #43 (line in Coconut source)
                args = self.args  #43 (line in Coconut source)
                return f"{_coconut_case_key_1}({', '.join(map(show, args))})"  #43 (line in Coconut source)
            if _coconut.isinstance(self, StringLiteral):  #44 (line in Coconut source)
                text = self.text  #44 (line in Coconut source)
                return show(text)  #44 (line in Coconut source)


            raise _coconut.NotImplementedError  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        @_coconut_tco  #40 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #40 (line in Coconut source)
        def __show__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #40 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #40 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
            if not _coconut_match_check_0:  #42 (line in Coconut source)
                if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #42 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Ident):  #42 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Ident and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Ident, 'Ident', 1)  #42 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #42 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_1[0]  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    key = _coconut_match_set_name_key  #42 (line in Coconut source)

                    return key  #42 (line in Coconut source)

            if not _coconut_match_check_0:  #43 (line in Coconut source)
                if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Call):  #43 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Call and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Call, 'Call', 2)  #43 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_3[0]  #43 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_3[1]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    key = _coconut_match_set_name_key  #43 (line in Coconut source)
                    args = _coconut_match_set_name_args  #43 (line in Coconut source)

                    return f"{key}({', '.join(map(show, args))})"  #43 (line in Coconut source)

            if not _coconut_match_check_0:  #44 (line in Coconut source)
                if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, StringLiteral):  #44 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is StringLiteral and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, StringLiteral, 'StringLiteral', 1)  #44 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #44 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_5[0]  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    text = _coconut_match_set_name_text  #44 (line in Coconut source)

                    return _coconut_tail_call_of(show)(text)  #44 (line in Coconut source)



            if _coconut_match_check_0 is False:  #40 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __show__', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #31 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TemplateExpr = _coconut.class_named(_coconut_py_str('TemplateExpr'))(_coconut_union_TemplateExpr)  #31 (line in Coconut source)
class Ident(_coconut_union_TemplateExpr, _coconut.NamedTuple("Ident", [("key", 'TemplateKey')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('key',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        key: TemplateKey  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #35 (line in Coconut source)
class Call(_coconut_union_TemplateExpr, _coconut.NamedTuple("Call", [("key", 'TemplateKey'), ("args", '_coconut.typing.Sequence[TemplateExpr]')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('key', 'args')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        key: TemplateKey  #36 (line in Coconut source)
        args: _coconut.typing.Sequence[TemplateExpr]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, args,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'args'))  #36 (line in Coconut source)
class StringLiteral(_coconut_union_TemplateExpr, _coconut.NamedTuple("StringLiteral", [("text", 'str')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('text',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        text: str  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #37 (line in Coconut source)

if TYPE_CHECKING:  #31 (line in Coconut source)
    TemplateExpr: _coconut.typing.TypeAlias = Ident | Call | StringLiteral  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_TemplateExpr.__union_variants__ = (Ident, Call, StringLiteral)  #31 (line in Coconut source)
    _coconut_union_TemplateExpr.__union__ = _coconut_union_TemplateExpr  #31 (line in Coconut source)
    TemplateExpr = _coconut_union_TemplateExpr  #31 (line in Coconut source)

class _coconut_union_TemplateElement(_coconut.union_base):  #47 (line in Coconut source)
    """
    data TemplateElement
        = Chunk String
        | Expr TemplateExpr
        | Escaped
        | If TemplateExpr [TemplateElement] (Maybe [TemplateElement])
        | For TemplateExpr [TemplateElement] (Maybe [TemplateElement])
        | Partial TemplateExpr
        | TrimL
        | TrimR
    """  #58 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Chunk], _coconut.typing.Type[Expr], _coconut.typing.Type[Escaped], _coconut.typing.Type[If], _coconut.typing.Type[For], _coconut.typing.Type[Partial], _coconut.typing.Type[TrimL], _coconut.typing.Type[TrimR]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TemplateElement]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('Chunk', 'Expr', 'Escaped', 'If', 'For', 'Partial', 'TrimL', 'TrimR')  #47 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TemplateElement = _coconut.class_named(_coconut_py_str('TemplateElement'))(_coconut_union_TemplateElement)  #47 (line in Coconut source)
class Chunk(_coconut_union_TemplateElement, _coconut.NamedTuple("Chunk", [("text", 'str')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('text',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        text: str  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #59 (line in Coconut source)
class Expr(_coconut_union_TemplateElement, _coconut.NamedTuple("Expr", [("expr", 'TemplateExpr')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('expr',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        expr: TemplateExpr  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expr,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expr',))  #60 (line in Coconut source)
class Escaped(_coconut_union_TemplateElement, _coconut.collections.namedtuple("Escaped", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)


class If(_coconut_union_TemplateElement, _coconut.NamedTuple("If", [("condition", 'TemplateExpr'), ("then", '_coconut.typing.Sequence[TemplateElement]'), ("otherwise", 'Maybe[_coconut.typing.Sequence[TemplateElement]]')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('condition', 'then', 'otherwise')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        condition: TemplateExpr  #63 (line in Coconut source)
        then: _coconut.typing.Sequence[TemplateElement]  #63 (line in Coconut source)
        otherwise: Maybe[_coconut.typing.Sequence[TemplateElement]]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (condition, then, otherwise,) = _coconut.data_field_getters(3)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('condition', 'then', 'otherwise'))  #63 (line in Coconut source)

class For(_coconut_union_TemplateElement, _coconut.NamedTuple("For", [("items", 'TemplateExpr'), ("body", '_coconut.typing.Sequence[TemplateElement]'), ("separator", 'Maybe[_coconut.typing.Sequence[TemplateElement]]')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('items', 'body', 'separator')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        items: TemplateExpr  #69 (line in Coconut source)
        body: _coconut.typing.Sequence[TemplateElement]  #69 (line in Coconut source)
        separator: Maybe[_coconut.typing.Sequence[TemplateElement]]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items, body, separator,) = _coconut.data_field_getters(3)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items', 'body', 'separator'))  #69 (line in Coconut source)

class Partial(_coconut_union_TemplateElement, _coconut.NamedTuple("Partial", [("path", 'TemplateExpr')]), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('path',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        path: TemplateExpr  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #75 (line in Coconut source)
class TrimL(_coconut_union_TemplateElement, _coconut.collections.namedtuple("TrimL", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

class TrimR(_coconut_union_TemplateElement, _coconut.collections.namedtuple("TrimR", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)



if TYPE_CHECKING:  #47 (line in Coconut source)
    TemplateElement: _coconut.typing.TypeAlias = Chunk | Expr | Escaped | If | For | Partial | TrimL | TrimR  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_TemplateElement.__union_variants__ = (Chunk, Expr, Escaped, If, For, Partial, TrimL, TrimR)  #47 (line in Coconut source)
    _coconut_union_TemplateElement.__union__ = _coconut_union_TemplateElement  #47 (line in Coconut source)
    TemplateElement = _coconut_union_TemplateElement  #47 (line in Coconut source)

if TYPE_CHECKING:  #80 (line in Coconut source)
    _Elements = _coconut.TypeAliasType("_Elements", 'T.List[TemplateElement]')  # type: _coconut.typing.TypeAlias  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    _Elements = _coconut_type_alias('_Elements', 'T.List[TemplateElement]', _coconut.globals())  #80 (line in Coconut source)



@_coconut_tco  #83 (line in Coconut source)
def parseTemplateElemsFile(path: str, text: str) -> Either[str, _Elements]:  #83 (line in Coconut source)
    """
    parseTemplateElemsFile :: FilePath -> String -> Either String [TemplateElement]
    """  #86 (line in Coconut source)
    _coconut_case_match_to_0 = parse(_whole(), path, text)  #87 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
    if TYPE_CHECKING:  #88 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #88 (line in Coconut source)
        _coconut_match_set_name_elements = _coconut.unmatched  #88 (line in Coconut source)
        elements = _coconut.unmatched  #88 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #88 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #88 (line in Coconut source)
            _coconut_match_set_name_elements = _coconut_match_temp_6[0]  #88 (line in Coconut source)
            _coconut_case_match_check_0 = True  #88 (line in Coconut source)
    if _coconut_case_match_check_0:  #88 (line in Coconut source)
        elements = _coconut_match_set_name_elements  #88 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #88 (line in Coconut source)
        return _coconut_tail_call_of(Right)(elements)  #89 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #90 (line in Coconut source)
        if TYPE_CHECKING:  #90 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #90 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #90 (line in Coconut source)
            err = _coconut.unmatched  #90 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #90 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #90 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_7[0]  #90 (line in Coconut source)
                _coconut_case_match_check_0 = True  #90 (line in Coconut source)
        if _coconut_case_match_check_0:  #90 (line in Coconut source)
            err = _coconut_match_set_name_err  #90 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #90 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"Cannot parse template {err}")  #91 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #87 (line in Coconut source)
        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #87 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #87 (line in Coconut source)
                _coconut.match_already_handled()  #87 (line in Coconut source)
            else:  #87 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #87 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTemplateElemsFile)  #83 (line in Coconut source)


@do  #94 (line in Coconut source)
@_coconut_lazy_annotated  #95 (line in Coconut source)
async def _whole() -> Parsec[_Elements]:  #95 (line in Coconut source)
    elements = await templateElems  #96 (line in Coconut source)
    await eof  #97 (line in Coconut source)
    return pure(elements)  #98 (line in Coconut source)



def _left(trims: bool) -> _Elements:  #101 (line in Coconut source)
    return [TrimL(),] if trims else []  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_left)  #101 (line in Coconut source)


def _right(trims: bool) -> _Elements:  #104 (line in Coconut source)
    return [TrimR(),] if trims else []  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right)  #104 (line in Coconut source)


_trim_open: Parsec[bool] = T.cast(  #107 (line in Coconut source)
    T.Any, char("$")  #108 (line in Coconut source)
    ).__bind__(lambda _: optionMaybe(try_(char("-")))).__fmap__((_coconut_complex_partial(isinstance, {1: Just}, 2, ())))  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)

_trim_close: Parsec[bool] = T.cast(  #111 (line in Coconut source)
    T.Any, optionMaybe(char("-"))  #112 (line in Coconut source)
    ).__bind__(lambda found: char("$").__fmap__(lambda _: (isinstance)(found, Just)))  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


@do  #116 (line in Coconut source)
@_coconut_lazy_annotated  #117 (line in Coconut source)
async def _between(  #117 (line in Coconut source)
    start: str,  #118 (line in Coconut source)
    end: str,  #119 (line in Coconut source)
    inner: _coconut.typing.Callable[[], Parsec[T.Any]]  #120 (line in Coconut source)
    ) -> Parsec[(_coconut.typing.Tuple[bool, T.Any, bool])]:  #121 (line in Coconut source)
    """Something in $s, and whether the spaces before and after those are to be trimmed."""  #122 (line in Coconut source)
    before = await _trim_open  #123 (line in Coconut source)
    await string(start)  #124 (line in Coconut source)
    x = await inner()  #125 (line in Coconut source)
    await string(end)  #126 (line in Coconut source)
    after = await _trim_close  #127 (line in Coconut source)
    return pure((before, x, after))  #128 (line in Coconut source)



_nothing: _coconut.typing.Callable[[], Parsec[T.Any]] = lambda: T.cast(T.Any, pure(()))  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)


@do  #134 (line in Coconut source)
@_coconut_lazy_annotated  #135 (line in Coconut source)
async def _expr_element() -> Parsec[_Elements]:  #135 (line in Coconut source)
    before, found, after = await _between("", "", lambda: _expr)  #136 (line in Coconut source)
    return pure([*_left(before), Expr(found), *_right(after)])  #137 (line in Coconut source)



@do  #140 (line in Coconut source)
@_coconut_lazy_annotated  #141 (line in Coconut source)
async def _partial_element() -> Parsec[_Elements]:  #141 (line in Coconut source)
    before, found, after = await _between("partial(", ")", lambda: _expr)  #142 (line in Coconut source)
    return pure([*_left(before), Partial(found), *_right(after)])  #143 (line in Coconut source)



@do  #146 (line in Coconut source)
@_coconut_lazy_annotated  #147 (line in Coconut source)
async def _clause(name: str) -> Parsec[(_coconut.typing.Tuple[bool, _Elements, bool])]:  #147 (line in Coconut source)
    before, _, after = await _between(name, "", _nothing)  #148 (line in Coconut source)
    elements = await templateElems  #149 (line in Coconut source)
    return pure((before, elements, after))  #150 (line in Coconut source)



@do  #153 (line in Coconut source)
@_coconut_lazy_annotated  #154 (line in Coconut source)
async def _block(  #154 (line in Coconut source)
    start: str,  #155 (line in Coconut source)
    middle: str,  #156 (line in Coconut source)
    end: str,  #157 (line in Coconut source)
    make: _coconut.typing.Callable[[TemplateExpr, _coconut.typing.Sequence[TemplateElement], Maybe[_coconut.typing.Sequence[TemplateElement]]], TemplateElement]  #158 (line in Coconut source)
    ) -> Parsec[_Elements]:  #159 (line in Coconut source)
    """An if or a for, which might have an else or a sep."""  #160 (line in Coconut source)
    before, head, after = await _between(start + "(", ")", lambda: _expr)  #161 (line in Coconut source)
    first = await templateElems  #162 (line in Coconut source)
    other = await optionMaybe(try_(_clause(middle)))  #163 (line in Coconut source)
    before_end, _, after_end = await _between(end, "", _nothing)  #164 (line in Coconut source)
    body, rest = _branches(first, other, before_end)  #165 (line in Coconut source)
    return pure(  #166 (line in Coconut source)
        [*_left(before), make(head, [*_right(after), *body], rest), *_right(after_end)])  #167 (line in Coconut source)



if TYPE_CHECKING:  #171 (line in Coconut source)
    def _branches(first: _Elements, other: Maybe[(_coconut.typing.Tuple[bool, _Elements, bool])], trims: bool) -> (_coconut.typing.Tuple[_Elements, Maybe[_coconut.typing.Sequence[TemplateElement]]]):  #171 (line in Coconut source)
        """What's in both parts of a block, and at their ends."""  #171 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #171 (line in Coconut source)
            if _coconut.isinstance(other, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #171 (line in Coconut source)
                pass  #171 (line in Coconut source)
            elif _coconut.isinstance(other, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #171 (line in Coconut source)
                _coconut.match_unhandled(other)  #171 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(other))[0]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 3:  #171 (line in Coconut source)
                    pass  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #171 (line in Coconut source)
            else:  #171 (line in Coconut source)
                _coconut.match_must_be_total(other)  #171 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #178 (line in Coconut source)
        if _coconut.is_instance(other, _coconut_case_instance_0):  #178 (line in Coconut source)
            return ([*first, *_left(trims)], Nothing())  #178 (line in Coconut source)
        if _coconut.isinstance(other, Just) and _coconut.bool():  #179 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(other))[0]  #179 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #179 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 3  #179 (line in Coconut source)
            before = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
            second = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
            after = _coconut_case_item_0[2]  # pyright: ignore[reportGeneralTypeIssues]  #179 (line in Coconut source)
            return ([*first, *_left(before)], Just([*_right(after), *second, *_left(trims)]))  #180 (line in Coconut source)


        raise _coconut.NotImplementedError  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    @_coconut_match_params('2 first, other, trims', {"first": '_Elements', "other": 'Maybe[(_coconut.typing.Tuple[bool, _Elements, bool])]', "trims": 'bool', "return": '(_coconut.typing.Tuple[_Elements, Maybe[_coconut.typing.Sequence[TemplateElement]]])'})  #171 (line in Coconut source)
    def _branches(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """What's in both parts of a block, and at their ends."""  #171 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #171 (line in Coconut source)
        if not _coconut_match_check_1:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("first" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("trims" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_args[0]  #178 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #178 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("trims")  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #178 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                    _coconut_match_set_name_trims = _coconut_match_temp_9  #178 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_1 = True  #178 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #178 (line in Coconut source)
                        _coconut_match_check_1 = None  #178 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                first = _coconut_match_set_name_first  #178 (line in Coconut source)
                trims = _coconut_match_set_name_trims  #178 (line in Coconut source)

                return ([*first, *_left(trims)], Nothing())  #178 (line in Coconut source)

        if not _coconut_match_check_1:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("first" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("trims" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #179 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("trims")  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #179 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    _coconut_match_set_name_trims = _coconut_match_temp_12  #179 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #179 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #179 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 3):  #179 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_14[0]  #179 (line in Coconut source)
                            _coconut_match_set_name_second = _coconut_match_temp_14[1]  #179 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_14[2]  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_1 = True  #179 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #179 (line in Coconut source)
                        _coconut_match_check_1 = None  #179 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, Just, 'Just', 1, ())  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                first = _coconut_match_set_name_first  #179 (line in Coconut source)
                before = _coconut_match_set_name_before  #179 (line in Coconut source)
                second = _coconut_match_set_name_second  #179 (line in Coconut source)
                after = _coconut_match_set_name_after  #179 (line in Coconut source)
                trims = _coconut_match_set_name_trims  #179 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #179 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(first, Just((before, second, after)), trims)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)

                return ([*first, *_left(before)], Just([*_right(after), *second, *_left(trims)]))  #180 (line in Coconut source)



        if not _coconut_match_check_1:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _branches', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #171 (line in Coconut source)




@do  #184 (line in Coconut source)
@_coconut_lazy_annotated  #185 (line in Coconut source)
async def _call() -> Parsec[TemplateExpr]:  #185 (line in Coconut source)
    key = await metadataKey  #186 (line in Coconut source)
    await char("(")  #187 (line in Coconut source)
    await spaces  #188 (line in Coconut source)
    args = await sepBy(_expr, _comma)  #189 (line in Coconut source)
    await spaces  #190 (line in Coconut source)
    await char(")")  #191 (line in Coconut source)
    return pure(Call(key, args))  #192 (line in Coconut source)



@do  #195 (line in Coconut source)
@_coconut_lazy_annotated  #196 (line in Coconut source)
async def _comma_() -> Parsec[T.Any]:  #196 (line in Coconut source)
    await spaces  #197 (line in Coconut source)
    await char(",")  #198 (line in Coconut source)
    return spaces  #199 (line in Coconut source)



_comma: Parsec[T.Any] = try_(_comma_())  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)


@do  #205 (line in Coconut source)
@_coconut_lazy_annotated  #206 (line in Coconut source)
async def _string_literal() -> Parsec[TemplateExpr]:  #206 (line in Coconut source)
    await char('"')  #207 (line in Coconut source)
    text = await many(noneOf('"').__bind__(lambda c: anyChar if c == "\\" else pure(c)))  #208 (line in Coconut source)
    await char('"')  #209 (line in Coconut source)
    return pure(StringLiteral("".join(text)))  #210 (line in Coconut source)



_expr: Parsec[TemplateExpr] = choice([  #213 (line in Coconut source)
    _string_literal(), try_(_call()), try_(metadataKey.__fmap__(Ident))])  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)

#: templateElems :: Parser [TemplateElement]
templateElems: Parsec[_Elements] = many(choice([  #218 (line in Coconut source)
    many1(noneOf("$")).__fmap__(lambda text: [Chunk("".join(text)),]),  #219 (line in Coconut source)
    try_(string("$$")).__fmap__(lambda _: [Escaped(),]),  #220 (line in Coconut source)
    try_(_block("if", "else", "endif", If)),  #221 (line in Coconut source)
    try_(_block("for", "sep", "endfor", For)),  #222 (line in Coconut source)
    try_(_partial_element()),  #223 (line in Coconut source)
    try_(_expr_element())  #224 (line in Coconut source)
    ])).__fmap__(_coconut_base_compose(flatten, (list, 0, False)))  #225 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)


__all__ = [  #228 (line in Coconut source)
    "TemplateKey",  #229 (line in Coconut source)
    "TemplateExpr",  #230 (line in Coconut source)
    "Ident",  #231 (line in Coconut source)
    "Call",  #232 (line in Coconut source)
    "StringLiteral",  #233 (line in Coconut source)
    "TemplateElement",  #234 (line in Coconut source)
    "Chunk",  #235 (line in Coconut source)
    "Expr",  #236 (line in Coconut source)
    "Escaped",  #237 (line in Coconut source)
    "If",  #238 (line in Coconut source)
    "For",  #239 (line in Coconut source)
    "Partial",  #240 (line in Coconut source)
    "TrimL",  #241 (line in Coconut source)
    "TrimR",  #242 (line in Coconut source)
    "parseTemplateElemsFile",  #243 (line in Coconut source)
    "templateElems"]  #244 (line in Coconut source)

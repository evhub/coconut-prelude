#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbc1b3619

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Python/Common/SrcLocation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Python.Common.SrcLocation: places in a source, and the parts of it
that things are in.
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

from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Language.Python.Common.Pretty import Pretty  #11 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import char  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import colon  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import comma  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import empty  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import integer  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import parens  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #12 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #15 (line in Coconut source)


@deriving(Ord)  #18 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SrcLocation'))  #19 (line in Coconut source)
class _coconut_union_SrcLocation(_coconut.union_base, Pretty):  #19 (line in Coconut source)
    """
    data SrcLocation = Sloc {...} | NoLocation
    -- one place in a source, whose rows and columns both start at 1
    """  #23 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Sloc], _coconut.typing.Type[NoLocation]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SrcLocation]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('Sloc', 'NoLocation')  #19 (line in Coconut source)
    __record_syntax__ = True  #28 (line in Coconut source)

    @_coconut_tco  #30 (line in Coconut source)
    def __pretty__(self: SrcLocation) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)
        return _coconut_tail_call_of(getSpan(self).__pretty__)()  #30 (line in Coconut source)


    if TYPE_CHECKING:  #32 (line in Coconut source)
        def __getSpan__(self: SrcLocation) -> SrcSpan:  # pyright: ignore[reportGeneralTypeIssues]  #32 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #32 (line in Coconut source)
                if _coconut.isinstance(self, Sloc) or _coconut.isinstance(self, NoLocation):  #32 (line in Coconut source)
                    pass  #32 (line in Coconut source)
                else:  #32 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #32 (line in Coconut source)
            if _coconut.isinstance(self, Sloc):  #34 (line in Coconut source)
                name = self.sloc_filename  #34 (line in Coconut source)
                row = self.sloc_row  #34 (line in Coconut source)
                column = self.sloc_column  #34 (line in Coconut source)
                return SpanPoint(name, row, column)  #34 (line in Coconut source)
            if _coconut.isinstance(self, NoLocation):  #35 (line in Coconut source)
                return SpanEmpty()  #35 (line in Coconut source)


            raise _coconut.NotImplementedError  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'SrcSpan'}, classdict=_coconut.locals())  #32 (line in Coconut source)
        def __getSpan__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #32 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #32 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            if not _coconut_match_check_0:  #34 (line in Coconut source)
                if _coconut_match_args_len == 1:  #34 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #34 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Sloc):  #34 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Sloc, 'Sloc', 3)  #34 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #34 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_1[0]  #34 (line in Coconut source)
                            _coconut_match_set_name_row = _coconut_match_temp_1[1]  #34 (line in Coconut source)
                            _coconut_match_set_name_column = _coconut_match_temp_1[2]  #34 (line in Coconut source)
                            if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    name = _coconut_match_set_name_name  #34 (line in Coconut source)
                    row = _coconut_match_set_name_row  #34 (line in Coconut source)
                    column = _coconut_match_set_name_column  #34 (line in Coconut source)

                    return SpanPoint(name, row, column)  #34 (line in Coconut source)

            if not _coconut_match_check_0:  #35 (line in Coconut source)
                if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, NoLocation):  #35 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, NoLocation, 'NoLocation', 0)  #35 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)

                    return SpanEmpty()  #35 (line in Coconut source)



            if _coconut_match_check_0 is False:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __getSpan__', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #19 (line in Coconut source)
class Sloc(_coconut_union_SrcLocation, _coconut.NamedTuple("Sloc", [("sloc_filename", 'str'), ("sloc_row", 'int'), ("sloc_column", 'int')]), _coconut.union_variant, Pretty):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('sloc_filename', 'sloc_row', 'sloc_column')  #24 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        sloc_filename: str  #24 (line in Coconut source)
        sloc_row: int  #24 (line in Coconut source)
        sloc_column: int  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sloc_filename, sloc_row, sloc_column,) = _coconut.data_field_getters(3)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #24 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #24 (line in Coconut source)
        __iter_getitem__ = None  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sloc_filename', 'sloc_row', 'sloc_column'))  #24 (line in Coconut source)
class NoLocation(_coconut_union_SrcLocation, _coconut.collections.namedtuple("NoLocation", ()), _coconut.union_variant, Pretty):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #25 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #25 (line in Coconut source)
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
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    SrcLocation: _coconut.typing.TypeAlias = Sloc | NoLocation  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_SrcLocation.__union_variants__ = (Sloc, NoLocation)  #19 (line in Coconut source)
    _coconut_union_SrcLocation.__union__ = _coconut_union_SrcLocation  #19 (line in Coconut source)
    SrcLocation = _coconut_union_SrcLocation  #19 (line in Coconut source)

@deriving(Ord)  #38 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SrcSpan'))  #39 (line in Coconut source)
class _coconut_union_SrcSpan(_coconut.union_base, Pretty):  #39 (line in Coconut source)
    """
    data SrcSpan = SpanCoLinear {...} | SpanMultiLine {...} | SpanPoint {...} | SpanEmpty
    -- a part of a source: in one line, on several, or a single character.
    --  Its last column is that of the last character in it
    """  #44 (line in Coconut source)

    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SpanCoLinear], _coconut.typing.Type[SpanMultiLine], _coconut.typing.Type[SpanPoint], _coconut.typing.Type[SpanEmpty]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SrcSpan]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('SpanCoLinear', 'SpanMultiLine', 'SpanPoint', 'SpanEmpty')  #39 (line in Coconut source)
    __record_syntax__ = True  #65 (line in Coconut source)

    if TYPE_CHECKING:  #67 (line in Coconut source)
        @_coconut_tco  #67 (line in Coconut source)
        def __pretty__(self: SrcSpan) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)

            if _coconut.isinstance(self, SpanEmpty):  #69 (line in Coconut source)
                return empty  #69 (line in Coconut source)
            if _coconut.isinstance(self, SpanPoint):  #70 (line in Coconut source)
                name = self.span_filename  #71 (line in Coconut source)
                row = self.span_row  #71 (line in Coconut source)
                column = self.span_column  #71 (line in Coconut source)
                return ((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U3e)(text(name), colon), _place(row, column)))  #71 (line in Coconut source)
            span = self  #73 (line in Coconut source)
            return ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U3e)(  #73 (line in Coconut source)
                text(span[0]), colon), _place(  #74 (line in Coconut source)
                    startRow(span), startCol(span))),  #75 (line in Coconut source)
                char("-")),  #76 (line in Coconut source)
                _place(endRow(span), endCol(span))))  #77 (line in Coconut source)

    else:  #67 (line in Coconut source)
        @_coconut_tco  #67 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Doc'}, classdict=_coconut.locals())  #67 (line in Coconut source)
        def __pretty__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #67 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #67 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #67 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
            if not _coconut_match_check_1:  #69 (line in Coconut source)
                if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #69 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, SpanEmpty):  #69 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, SpanEmpty, 'SpanEmpty', 0)  #69 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #69 (line in Coconut source)
                            if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                _coconut_match_check_1 = True  #69 (line in Coconut source)
                if _coconut_match_check_1:  #69 (line in Coconut source)

                    return empty  #69 (line in Coconut source)

            if not _coconut_match_check_1:  #70 (line in Coconut source)
                if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #70 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, SpanPoint):  #70 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, SpanPoint, 'SpanPoint', 3)  #70 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #70 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_7[0]  #70 (line in Coconut source)
                            _coconut_match_set_name_row = _coconut_match_temp_7[1]  #70 (line in Coconut source)
                            _coconut_match_set_name_column = _coconut_match_temp_7[2]  #70 (line in Coconut source)
                            if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                _coconut_match_check_1 = True  #70 (line in Coconut source)
                if _coconut_match_check_1:  #70 (line in Coconut source)
                    name = _coconut_match_set_name_name  #70 (line in Coconut source)
                    row = _coconut_match_set_name_row  #70 (line in Coconut source)
                    column = _coconut_match_set_name_column  #70 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U2b_U3e))((_coconut_op_U3c_U3e)(text(name), colon), _place(row, column))  #71 (line in Coconut source)

            if not _coconut_match_check_1:  #73 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("span" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("span")  #73 (line in Coconut source)
                    _coconut_match_set_name_span = _coconut_match_temp_8  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_1 = True  #73 (line in Coconut source)
                if _coconut_match_check_1:  #73 (line in Coconut source)
                    span = _coconut_match_set_name_span  #73 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)((_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U3e)(text(span[0]), colon), _place(  #74 (line in Coconut source)
                            startRow(span), startCol(span))),  #75 (line in Coconut source)
                        char("-")),  #76 (line in Coconut source)
                        _place(endRow(span), endCol(span)))  #77 (line in Coconut source)


            if _coconut_match_check_1 is False:  #67 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __pretty__', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)




    def __getSpan__(self: SrcSpan) -> SrcSpan:  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
        return T.cast(SrcSpan, self)  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #39 (line in Coconut source)
class SpanCoLinear(_coconut_union_SrcSpan, _coconut.NamedTuple("SpanCoLinear", [("span_filename", 'str'), ("span_row", 'int'), ("span_start_column", 'int'), ("span_end_column", 'int')]), _coconut.union_variant, Pretty):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('span_filename', 'span_row', 'span_start_column', 'span_end_column')  #46 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        span_filename: str  #46 (line in Coconut source)
        span_row: int  #46 (line in Coconut source)
        span_start_column: int  #46 (line in Coconut source)
        span_end_column: int  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (span_filename, span_row, span_start_column, span_end_column,) = _coconut.data_field_getters(4)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #46 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #46 (line in Coconut source)
        __iter_getitem__ = None  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('span_filename', 'span_row', 'span_start_column', 'span_end_column'))  #46 (line in Coconut source)

class SpanMultiLine(_coconut_union_SrcSpan, _coconut.NamedTuple("SpanMultiLine", [("span_filename", 'str'), ("span_start_row", 'int'), ("span_start_column", 'int'), ("span_end_row", 'int'), ("span_end_column", 'int')]), _coconut.union_variant, Pretty):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('span_filename', 'span_start_row', 'span_start_column', 'span_end_row', 'span_end_column')  #53 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        span_filename: str  #53 (line in Coconut source)
        span_start_row: int  #53 (line in Coconut source)
        span_start_column: int  #53 (line in Coconut source)
        span_end_row: int  #53 (line in Coconut source)
        span_end_column: int  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (span_filename, span_start_row, span_start_column, span_end_row, span_end_column,) = _coconut.data_field_getters(5)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #53 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #53 (line in Coconut source)
        __iter_getitem__ = None  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('span_filename', 'span_start_row', 'span_start_column', 'span_end_row', 'span_end_column'))  #53 (line in Coconut source)

class SpanPoint(_coconut_union_SrcSpan, _coconut.NamedTuple("SpanPoint", [("span_filename", 'str'), ("span_row", 'int'), ("span_column", 'int')]), _coconut.union_variant, Pretty):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('span_filename', 'span_row', 'span_column')  #61 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        span_filename: str  #61 (line in Coconut source)
        span_row: int  #61 (line in Coconut source)
        span_column: int  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (span_filename, span_row, span_column,) = _coconut.data_field_getters(3)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #61 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #61 (line in Coconut source)
        __iter_getitem__ = None  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('span_filename', 'span_row', 'span_column'))  #61 (line in Coconut source)
class SpanEmpty(_coconut_union_SrcSpan, _coconut.collections.namedtuple("SpanEmpty", ()), _coconut.union_variant, Pretty):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #62 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #62 (line in Coconut source)
        __iter_getitem__ = None  #62 (line in Coconut source)


if TYPE_CHECKING:  #39 (line in Coconut source)
    SrcSpan: _coconut.typing.TypeAlias = SpanCoLinear | SpanMultiLine | SpanPoint | SpanEmpty  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_SrcSpan.__union_variants__ = (SpanCoLinear, SpanMultiLine, SpanPoint, SpanEmpty)  #39 (line in Coconut source)
    _coconut_union_SrcSpan.__union__ = _coconut_union_SrcSpan  #39 (line in Coconut source)
    SrcSpan = _coconut_union_SrcSpan  #39 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def _place(row: int, column: int) -> Doc:  #83 (line in Coconut source)
    return _coconut_tail_call_of(parens)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #83 (line in Coconut source)
        integer(row), comma), integer(column)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #83 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def getSpan(x: T.Any) -> SrcSpan:  #88 (line in Coconut source)
        """
    getSpan :: Span a => a -> SrcSpan
    -- where something is: a part of a syntax tree, a token, or everything in a
    --  list, a pair, a Maybe, or an Either
    """  #88 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_item_0 = x  #95 (line in Coconut source)
        if _coconut.bool():  #95 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #95 (line in Coconut source)
            return method(_coconut_case_x_0, "__getSpan__")()  #95 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #96 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #96 (line in Coconut source)
            return getSpan(_coconut_case_x_1)  #96 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #97 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #97 (line in Coconut source)
            return SpanEmpty()  #97 (line in Coconut source)
        if (_coconut.isinstance(x, Left) or _coconut.isinstance(x, Right)):  #98 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #98 (line in Coconut source)
            return getSpan(_coconut_case_x_2)  #98 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #99 (line in Coconut source)
        _coconut_case_item_1 = x  #99 (line in Coconut source)
        if _coconut.bool():  #99 (line in Coconut source)
            return SpanEmpty()  #99 (line in Coconut source)
        xs = x  #100 (line in Coconut source)
        return (combineSrcSpans)(getSpan(xs[0]), getSpan(xs[-1]))  #100 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'SrcSpan'})  #88 (line in Coconut source)
    def getSpan(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        """
    getSpan :: Span a => a -> SrcSpan
    -- where something is: a part of a syntax tree, a token, or everything in a
    --  list, a pair, a Maybe, or an Either
    """  #88 (line in Coconut source)
        while True:  #88 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #88 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
            if not _coconut_match_check_2:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                    if (defines)(_coconut_match_temp_9, "__getSpan__"):  #95 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_2 = True  #95 (line in Coconut source)
                if _coconut_match_check_2:  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__getSpan__"))()  #95 (line in Coconut source)

            if not _coconut_match_check_2:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
                if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #96 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #96 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #96 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #96 (line in Coconut source)
                            if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                _coconut_match_check_2 = True  #96 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #96 (line in Coconut source)
                            _coconut_match_check_2 = None  #96 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, Just, 'Just', 1, ())  #96 (line in Coconut source)
                if _coconut_match_check_2:  #96 (line in Coconut source)
                    x = _coconut_match_set_name_x  #96 (line in Coconut source)

                    try:  #96 (line in Coconut source)
                        _coconut_tre_check_0 = getSpan is _coconut_recursive_func_0  #96 (line in Coconut source)
                    except _coconut.NameError:  #96 (line in Coconut source)
                        _coconut_tre_check_0 = False  #96 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #96 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #96 (line in Coconut source)
                        continue  #96 (line in Coconut source)
                    else:  #96 (line in Coconut source)
                        return _coconut_tail_call_of(getSpan)(x)  #96 (line in Coconut source)


            if not _coconut_match_check_2:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
                if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #97 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #97 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #97 (line in Coconut source)
                            if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                _coconut_match_check_2 = True  #97 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #97 (line in Coconut source)
                            _coconut_match_check_2 = None  #97 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, Nothing, 'Nothing', 0, ())  #97 (line in Coconut source)
                if _coconut_match_check_2:  #97 (line in Coconut source)

                    return SpanEmpty()  #97 (line in Coconut source)

            if not _coconut_match_check_2:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #98 (line in Coconut source)
                if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_2 = True  #98 (line in Coconut source)
                if _coconut_match_check_2:  #98 (line in Coconut source)
                    _coconut_match_check_2 = False  #98 (line in Coconut source)
                    if not _coconut_match_check_2:  #98 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #98 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Left, 'Left', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #98 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_15[0]  #98 (line in Coconut source)
                                _coconut_match_check_2 = True  #98 (line in Coconut source)
                        if _coconut_match_check_2:  #98 (line in Coconut source)
                            x = _coconut_match_set_name_x  #98 (line in Coconut source)

                    if not _coconut_match_check_2:  #98 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14  #98 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #98 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Right, 'Right', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #98 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_17[0]  #98 (line in Coconut source)
                                _coconut_match_check_2 = True  #98 (line in Coconut source)
                        if _coconut_match_check_2:  #98 (line in Coconut source)
                            x = _coconut_match_set_name_x  #98 (line in Coconut source)

                if _coconut_match_check_2:  #98 (line in Coconut source)

                    try:  #98 (line in Coconut source)
                        _coconut_tre_check_0 = getSpan is _coconut_recursive_func_0  #98 (line in Coconut source)
                    except _coconut.NameError:  #98 (line in Coconut source)
                        _coconut_tre_check_0 = False  #98 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #98 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #98 (line in Coconut source)
                        continue  #98 (line in Coconut source)
                    else:  #98 (line in Coconut source)
                        return _coconut_tail_call_of(getSpan)(x)  #98 (line in Coconut source)


            if not _coconut_match_check_2:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
                if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_2 = True  #99 (line in Coconut source)
                _coconut_match_temp_19 = False  #99 (line in Coconut source)
                if _coconut_match_check_2:  #99 (line in Coconut source)
                    _coconut_match_check_2 = False  #99 (line in Coconut source)
                    if not _coconut_match_check_2:  #99 (line in Coconut source)
                        if _coconut_match_temp_18 == ():  #99 (line in Coconut source)
                            _coconut_match_check_2 = True  #99 (line in Coconut source)

                    if not _coconut_match_check_2:  #99 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 0):  #99 (line in Coconut source)
                            _coconut_match_check_2 = True  #99 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #99 (line in Coconut source)
                            _coconut_match_temp_19 = True  #99 (line in Coconut source)

                if _coconut_match_check_2:  #99 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (_coconut_match_temp_19):  #99 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==() | [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)

                    return SpanEmpty()  #99 (line in Coconut source)

            if not _coconut_match_check_2:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #100 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_20  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_2 = True  #100 (line in Coconut source)
                if _coconut_match_check_2:  #100 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #100 (line in Coconut source)

                    return _coconut_tail_call_of((combineSrcSpans))(getSpan(xs[0]), getSpan(xs[-1]))  #100 (line in Coconut source)



            if not _coconut_match_check_2:  #88 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def getSpan', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #88 (line in Coconut source)
            return None  #88 (line in Coconut source)

    _coconut_recursive_func_0 = getSpan  #88 (line in Coconut source)



@_coconut_tco  #103 (line in Coconut source)
def spanning(x: T.Any, y: T.Any) -> SrcSpan:  #103 (line in Coconut source)
    """
    spanning :: (Span a, Span b) => a -> b -> SrcSpan
    -- everything from the start of one thing to the end of another
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(combineSrcSpans)(getSpan(x), getSpan(y))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanning)  #103 (line in Coconut source)


def initialSrcLocation(filename: str) -> SrcLocation:  #111 (line in Coconut source)
    """
    initialSrcLocation :: String -> SrcLocation
    -- the start of a file
    """  #115 (line in Coconut source)
    return Sloc(filename, 1, 1)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initialSrcLocation)  #111 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    def decColumn(n: int, loc: SrcLocation) -> SrcLocation:  #119 (line in Coconut source)
        """
    decColumn :: Int -> SrcLocation -> SrcLocation
    -- some columns to the left, if there are that many
    """  #119 (line in Coconut source)

        if _coconut.isinstance(loc, Sloc):  #125 (line in Coconut source)
            name = loc.sloc_filename  #125 (line in Coconut source)
            row = loc.sloc_row  #125 (line in Coconut source)
            column = loc.sloc_column  #125 (line in Coconut source)
            if n < column:  #125 (line in Coconut source)
                return Sloc(name, row, column - n)  #125 (line in Coconut source)
        return loc  #126 (line in Coconut source)


else:  #119 (line in Coconut source)
    @_coconut_match_params('0 n, loc', {"n": 'int', "loc": 'SrcLocation', "return": 'SrcLocation'})  #119 (line in Coconut source)
    def decColumn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    decColumn :: Int -> SrcLocation -> SrcLocation
    -- some columns to the left, if there are that many
    """  #119 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_3:  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #125 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #125 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Sloc):  #125 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, Sloc, 'Sloc', 3)  #125 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_22[0]  #125 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_22[1]  #125 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_22[2]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_3 = True  #125 (line in Coconut source)
            if _coconut_match_check_3:  #125 (line in Coconut source)
                n = _coconut_match_set_name_n  #125 (line in Coconut source)
                name = _coconut_match_set_name_name  #125 (line in Coconut source)
                row = _coconut_match_set_name_row  #125 (line in Coconut source)
                column = _coconut_match_set_name_column  #125 (line in Coconut source)
                if n < column:  #125 (line in Coconut source)

                    return Sloc(name, row, column - n)  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_match_check_3 = False  #125 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("loc" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("loc")  #126 (line in Coconut source)
                _coconut_match_set_name_loc = _coconut_match_temp_23  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                loc = _coconut_match_set_name_loc  #126 (line in Coconut source)

                return loc  #126 (line in Coconut source)



        if _coconut_match_check_3 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def decColumn', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




if TYPE_CHECKING:  #129 (line in Coconut source)
    def incColumn(n: int, loc: SrcLocation) -> SrcLocation:  #129 (line in Coconut source)
        """
    incColumn :: Int -> SrcLocation -> SrcLocation
    """  #129 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #129 (line in Coconut source)
            if _coconut.isinstance(loc, Sloc) or _coconut.isinstance(loc, NoLocation):  #129 (line in Coconut source)
                pass  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(loc)  #129 (line in Coconut source)
        if _coconut.isinstance(loc, Sloc):  #134 (line in Coconut source)
            name = loc.sloc_filename  #134 (line in Coconut source)
            row = loc.sloc_row  #134 (line in Coconut source)
            column = loc.sloc_column  #134 (line in Coconut source)
            return Sloc(name, row, column + n)  #134 (line in Coconut source)
        if _coconut.isinstance(loc, NoLocation):  #135 (line in Coconut source)
            return NoLocation()  #135 (line in Coconut source)


        raise _coconut.NotImplementedError  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_match_params('2 n, loc', {"n": 'int', "loc": 'SrcLocation', "return": 'SrcLocation'})  #129 (line in Coconut source)
    def incColumn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """
    incColumn :: Int -> SrcLocation -> SrcLocation
    """  #129 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_4:  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Sloc):  #134 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, Sloc, 'Sloc', 3)  #134 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_25[0]  #134 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_25[1]  #134 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_25[2]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_4 = True  #134 (line in Coconut source)
            if _coconut_match_check_4:  #134 (line in Coconut source)
                n = _coconut_match_set_name_n  #134 (line in Coconut source)
                name = _coconut_match_set_name_name  #134 (line in Coconut source)
                row = _coconut_match_set_name_row  #134 (line in Coconut source)
                column = _coconut_match_set_name_column  #134 (line in Coconut source)

                return Sloc(name, row, column + n)  #134 (line in Coconut source)

        if not _coconut_match_check_4:  #135 (line in Coconut source)
            if _coconut_match_args_len == 2:  #135 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, NoLocation):  #135 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, NoLocation, 'NoLocation', 0)  #135 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_4 = True  #135 (line in Coconut source)
            if _coconut_match_check_4:  #135 (line in Coconut source)

                return NoLocation()  #135 (line in Coconut source)



        if _coconut_match_check_4 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def incColumn', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




if TYPE_CHECKING:  #138 (line in Coconut source)
    def incTab(loc: SrcLocation) -> SrcLocation:  #138 (line in Coconut source)
        """
    incTab :: SrcLocation -> SrcLocation
    -- after a tab, which goes on to the next column after a multiple of 8
    """  #138 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #138 (line in Coconut source)
            if _coconut.isinstance(loc, Sloc) or _coconut.isinstance(loc, NoLocation):  #138 (line in Coconut source)
                pass  #138 (line in Coconut source)
            else:  #138 (line in Coconut source)
                _coconut.match_must_be_total(loc)  #138 (line in Coconut source)
        if _coconut.isinstance(loc, Sloc):  #144 (line in Coconut source)
            name = loc.sloc_filename  #144 (line in Coconut source)
            row = loc.sloc_row  #144 (line in Coconut source)
            column = loc.sloc_column  #144 (line in Coconut source)
            return Sloc(name, row, column + 8 - (column - 1) % 8)  #144 (line in Coconut source)
        if _coconut.isinstance(loc, NoLocation):  #145 (line in Coconut source)
            return NoLocation()  #145 (line in Coconut source)


        raise _coconut.NotImplementedError  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    @_coconut_match_params('1 loc', {"loc": 'SrcLocation', "return": 'SrcLocation'})  #138 (line in Coconut source)
    def incTab(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """
    incTab :: SrcLocation -> SrcLocation
    -- after a tab, which goes on to the next column after a multiple of 8
    """  #138 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        if not _coconut_match_check_5:  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Sloc):  #144 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_match_temp_28, Sloc, 'Sloc', 3)  #144 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_29[0]  #144 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_29[1]  #144 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_29[2]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_5 = True  #144 (line in Coconut source)
            if _coconut_match_check_5:  #144 (line in Coconut source)
                name = _coconut_match_set_name_name  #144 (line in Coconut source)
                row = _coconut_match_set_name_row  #144 (line in Coconut source)
                column = _coconut_match_set_name_column  #144 (line in Coconut source)

                return Sloc(name, row, column + 8 - (column - 1) % 8)  #144 (line in Coconut source)

        if not _coconut_match_check_5:  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, NoLocation):  #145 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, NoLocation, 'NoLocation', 0)  #145 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_5 = True  #145 (line in Coconut source)
            if _coconut_match_check_5:  #145 (line in Coconut source)

                return NoLocation()  #145 (line in Coconut source)



        if _coconut_match_check_5 is False:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def incTab', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)




if TYPE_CHECKING:  #148 (line in Coconut source)
    def incLine(n: int, loc: SrcLocation) -> SrcLocation:  #148 (line in Coconut source)
        """
    incLine :: Int -> SrcLocation -> SrcLocation
    -- the start of a later line
    """  #148 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #148 (line in Coconut source)
            if _coconut.isinstance(loc, Sloc) or _coconut.isinstance(loc, NoLocation):  #148 (line in Coconut source)
                pass  #148 (line in Coconut source)
            else:  #148 (line in Coconut source)
                _coconut.match_must_be_total(loc)  #148 (line in Coconut source)
        if _coconut.isinstance(loc, Sloc):  #154 (line in Coconut source)
            name = loc.sloc_filename  #154 (line in Coconut source)
            row = loc.sloc_row  #154 (line in Coconut source)
            return Sloc(name, row + n, 1)  #154 (line in Coconut source)
        if _coconut.isinstance(loc, NoLocation):  #155 (line in Coconut source)
            return NoLocation()  #155 (line in Coconut source)


        raise _coconut.NotImplementedError  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    @_coconut_match_params('2 n, loc', {"n": 'int', "loc": 'SrcLocation', "return": 'SrcLocation'})  #148 (line in Coconut source)
    def incLine(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """
    incLine :: Int -> SrcLocation -> SrcLocation
    -- the start of a later line
    """  #148 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        if not _coconut_match_check_6:  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Sloc):  #154 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, Sloc, 'Sloc', 3)  #154 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_33[0]  #154 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_33[1]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_6 = True  #154 (line in Coconut source)
            if _coconut_match_check_6:  #154 (line in Coconut source)
                n = _coconut_match_set_name_n  #154 (line in Coconut source)
                name = _coconut_match_set_name_name  #154 (line in Coconut source)
                row = _coconut_match_set_name_row  #154 (line in Coconut source)

                return Sloc(name, row + n, 1)  #154 (line in Coconut source)

        if not _coconut_match_check_6:  #155 (line in Coconut source)
            if _coconut_match_args_len == 2:  #155 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, NoLocation):  #155 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_34, NoLocation, 'NoLocation', 0)  #155 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_6 = True  #155 (line in Coconut source)
            if _coconut_match_check_6:  #155 (line in Coconut source)

                return NoLocation()  #155 (line in Coconut source)



        if _coconut_match_check_6 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def incLine', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




if TYPE_CHECKING:  #158 (line in Coconut source)
    def spanStartPoint(span: SrcSpan) -> SrcSpan:  #158 (line in Coconut source)
        """
    spanStartPoint :: SrcSpan -> SrcSpan
    -- only the first character
    """  #158 (line in Coconut source)

        if _coconut.isinstance(span, SpanEmpty):  #164 (line in Coconut source)
            return SpanEmpty()  #164 (line in Coconut source)
        return SpanPoint(span[0], startRow(span), startCol(span))  #165 (line in Coconut source)


else:  #158 (line in Coconut source)
    @_coconut_match_params('0 span', {"span": 'SrcSpan', "return": 'SrcSpan'})  #158 (line in Coconut source)
    def spanStartPoint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)
        """
    spanStartPoint :: SrcSpan -> SrcSpan
    -- only the first character
    """  #158 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        if not _coconut_match_check_7:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, SpanEmpty):  #164 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, SpanEmpty, 'SpanEmpty', 0)  #164 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_7 = True  #164 (line in Coconut source)
            if _coconut_match_check_7:  #164 (line in Coconut source)

                return SpanEmpty()  #164 (line in Coconut source)

        if not _coconut_match_check_7:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("span" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("span")  #165 (line in Coconut source)
                _coconut_match_set_name_span = _coconut_match_temp_38  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_7 = True  #165 (line in Coconut source)
            if _coconut_match_check_7:  #165 (line in Coconut source)
                span = _coconut_match_set_name_span  #165 (line in Coconut source)

                return SpanPoint(span[0], startRow(span), startCol(span))  #165 (line in Coconut source)



        if _coconut_match_check_7 is False:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def spanStartPoint', _coconut_match_args, _coconut_match_kwargs)  #158 (line in Coconut source)




if TYPE_CHECKING:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def mkSrcSpan(start: SrcLocation, end: SrcLocation) -> SrcSpan:  #168 (line in Coconut source)
        """
    mkSrcSpan :: SrcLocation -> SrcLocation -> SrcSpan
    -- from one place to another, which isn't before it
    """  #168 (line in Coconut source)

        if _coconut.isinstance(start, Sloc) and _coconut.isinstance(end, Sloc):  #174 (line in Coconut source)
            name = start.sloc_filename  #174 (line in Coconut source)
            row1 = start.sloc_row  #174 (line in Coconut source)
            column1 = start.sloc_column  #174 (line in Coconut source)
            row2 = end.sloc_row  #174 (line in Coconut source)
            column2 = end.sloc_column  #174 (line in Coconut source)
            return _from_to(  #174 (line in Coconut source)
                name, row1, column1, row2, column2)  #175 (line in Coconut source)
        return SpanEmpty()  #177 (line in Coconut source)


else:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    @_coconut_match_params('2 start, end', {"start": 'SrcLocation', "end": 'SrcLocation', "return": 'SrcSpan'})  #168 (line in Coconut source)
    def mkSrcSpan(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)
        """
    mkSrcSpan :: SrcLocation -> SrcLocation -> SrcSpan
    -- from one place to another, which isn't before it
    """  #168 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
        if not _coconut_match_check_8:  #174 (line in Coconut source)
            if _coconut_match_args_len == 2:  #174 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #174 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_39, Sloc)) and (_coconut.isinstance(_coconut_match_temp_40, Sloc)):  #174 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_39, Sloc, 'Sloc', 3)  #174 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_40, Sloc, 'Sloc', 3)  #174 (line in Coconut source)
                    if (_coconut_match_temp_41 is not None) and (_coconut_match_temp_42 is not None):  #174 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_41[0]  #174 (line in Coconut source)
                        _coconut_match_set_name_row1 = _coconut_match_temp_41[1]  #174 (line in Coconut source)
                        _coconut_match_set_name_column1 = _coconut_match_temp_41[2]  #174 (line in Coconut source)
                        _coconut_match_set_name_row2 = _coconut_match_temp_42[1]  #174 (line in Coconut source)
                        _coconut_match_set_name_column2 = _coconut_match_temp_42[2]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_8 = True  #174 (line in Coconut source)
            if _coconut_match_check_8:  #174 (line in Coconut source)
                name = _coconut_match_set_name_name  #174 (line in Coconut source)
                row1 = _coconut_match_set_name_row1  #174 (line in Coconut source)
                column1 = _coconut_match_set_name_column1  #174 (line in Coconut source)
                row2 = _coconut_match_set_name_row2  #174 (line in Coconut source)
                column2 = _coconut_match_set_name_column2  #174 (line in Coconut source)

                return _coconut_tail_call_of(_from_to)(  #174 (line in Coconut source)
                    name, row1, column1, row2, column2)  #175 (line in Coconut source)

        if not _coconut_match_check_8:  #177 (line in Coconut source)
            if _coconut_match_args_len == 2:  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_8 = True  #177 (line in Coconut source)
            if _coconut_match_check_8:  #177 (line in Coconut source)

                return SpanEmpty()  #177 (line in Coconut source)



        if _coconut_match_check_8 is False:  #168 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mkSrcSpan', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)




if TYPE_CHECKING:  #180 (line in Coconut source)
    def _from_to(name: str, row1: int, column1: int, row2: int, column2: int) -> SrcSpan:  #180 (line in Coconut source)

        if row1 != row2:  #182 (line in Coconut source)
            return SpanMultiLine(  #182 (line in Coconut source)
                name, row1, column1, row2, column2)  #183 (line in Coconut source)
        if column2 <= column1:  #185 (line in Coconut source)
            _coconut_case_row_0 = row1  #185 (line in Coconut source)
            return SpanPoint(  #185 (line in Coconut source)
                name, _coconut_case_row_0, column1)  #186 (line in Coconut source)
        _coconut_case_row_1 = row1  #188 (line in Coconut source)
        return SpanCoLinear(name, _coconut_case_row_1, column1, column2)  #188 (line in Coconut source)


else:  #180 (line in Coconut source)
    @_coconut_match_params('0 name, row1, column1, row2, column2', {"name": 'str', "row1": 'int', "column1": 'int', "row2": 'int', "column2": 'int', "return": 'SrcSpan'})  #180 (line in Coconut source)
    def _from_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #180 (line in Coconut source)
        if not _coconut_match_check_9:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("row1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("column1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("row2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("column2" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #182 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("row1")  #182 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("column1")  #182 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("row2")  #182 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("column2")  #182 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_43  #182 (line in Coconut source)
                _coconut_match_set_name_row1 = _coconut_match_temp_44  #182 (line in Coconut source)
                _coconut_match_set_name_column1 = _coconut_match_temp_45  #182 (line in Coconut source)
                _coconut_match_set_name_row2 = _coconut_match_temp_46  #182 (line in Coconut source)
                _coconut_match_set_name_column2 = _coconut_match_temp_47  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_9 = True  #182 (line in Coconut source)
            if _coconut_match_check_9:  #182 (line in Coconut source)
                name = _coconut_match_set_name_name  #182 (line in Coconut source)
                row1 = _coconut_match_set_name_row1  #182 (line in Coconut source)
                column1 = _coconut_match_set_name_column1  #182 (line in Coconut source)
                row2 = _coconut_match_set_name_row2  #182 (line in Coconut source)
                column2 = _coconut_match_set_name_column2  #182 (line in Coconut source)
                if row1 != row2:  #182 (line in Coconut source)

                    return SpanMultiLine(  #182 (line in Coconut source)
                        name, row1, column1, row2, column2)  #183 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_9 = False  #182 (line in Coconut source)

        if not _coconut_match_check_9:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("name" not in _coconut_match_kwargs) and ("row" not in _coconut_match_kwargs) and ("column1" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("column2" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_match_args[1]  #185 (line in Coconut source)
                _coconut_match_set_name_column1 = _coconut_match_args[2]  #185 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("column2")  #185 (line in Coconut source)
                _coconut_match_set_name_column2 = _coconut_match_temp_48  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_9 = True  #185 (line in Coconut source)
            if _coconut_match_check_9:  #185 (line in Coconut source)
                name = _coconut_match_set_name_name  #185 (line in Coconut source)
                row = _coconut_match_set_name_row  #185 (line in Coconut source)
                column1 = _coconut_match_set_name_column1  #185 (line in Coconut source)
                column2 = _coconut_match_set_name_column2  #185 (line in Coconut source)
                if column2 <= column1:  #185 (line in Coconut source)

                    return SpanPoint(  #185 (line in Coconut source)
                        name, row, column1)  #186 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut_match_check_9 = False  #185 (line in Coconut source)

        if not _coconut_match_check_9:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("name" not in _coconut_match_kwargs) and ("row" not in _coconut_match_kwargs) and ("column1" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("column2" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #188 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_match_args[1]  #188 (line in Coconut source)
                _coconut_match_set_name_column1 = _coconut_match_args[2]  #188 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("column2")  #188 (line in Coconut source)
                _coconut_match_set_name_column2 = _coconut_match_temp_49  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_9 = True  #188 (line in Coconut source)
            if _coconut_match_check_9:  #188 (line in Coconut source)
                name = _coconut_match_set_name_name  #188 (line in Coconut source)
                row = _coconut_match_set_name_row  #188 (line in Coconut source)
                column1 = _coconut_match_set_name_column1  #188 (line in Coconut source)
                column2 = _coconut_match_set_name_column2  #188 (line in Coconut source)

                return SpanCoLinear(name, row, column1, column2)  #188 (line in Coconut source)



        if _coconut_match_check_9 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_to', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)




if TYPE_CHECKING:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def combineSrcSpans(x: SrcSpan, y: SrcSpan) -> SrcSpan:  #191 (line in Coconut source)
        """
    combineSrcSpans :: SrcSpan -> SrcSpan -> SrcSpan
    -- everything in both, and between them
    """  #191 (line in Coconut source)

        if _coconut.isinstance(x, SpanEmpty):  #197 (line in Coconut source)
            return y  #197 (line in Coconut source)
        if _coconut.isinstance(y, SpanEmpty):  #198 (line in Coconut source)
            return x  #198 (line in Coconut source)
        return _from_to(  #199 (line in Coconut source)
            x[0], *min(_start(x), _start(y)), *max(_end(x), _end(y)))  #200 (line in Coconut source)


else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'SrcSpan', "y": 'SrcSpan', "return": 'SrcSpan'})  #191 (line in Coconut source)
    def combineSrcSpans(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)
        """
    combineSrcSpans :: SrcSpan -> SrcSpan -> SrcSpan
    -- everything in both, and between them
    """  #191 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #191 (line in Coconut source)
        if not _coconut_match_check_10:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #197 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, SpanEmpty):  #197 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_data_fields(_coconut_match_temp_50, SpanEmpty, 'SpanEmpty', 0)  #197 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_51  #197 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_10 = True  #197 (line in Coconut source)
            if _coconut_match_check_10:  #197 (line in Coconut source)
                y = _coconut_match_set_name_y  #197 (line in Coconut source)

                return y  #197 (line in Coconut source)

        if not _coconut_match_check_10:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #198 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #198 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, SpanEmpty):  #198 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_data_fields(_coconut_match_temp_53, SpanEmpty, 'SpanEmpty', 0)  #198 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_10 = True  #198 (line in Coconut source)
            if _coconut_match_check_10:  #198 (line in Coconut source)
                x = _coconut_match_set_name_x  #198 (line in Coconut source)

                return x  #198 (line in Coconut source)

        if not _coconut_match_check_10:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #199 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #199 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_55  #199 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_56  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_10 = True  #199 (line in Coconut source)
            if _coconut_match_check_10:  #199 (line in Coconut source)
                x = _coconut_match_set_name_x  #199 (line in Coconut source)
                y = _coconut_match_set_name_y  #199 (line in Coconut source)

                return _coconut_tail_call_of(_from_to)(  #199 (line in Coconut source)
                    x[0], *min(_start(x), _start(y)), *max(_end(x), _end(y)))  #200 (line in Coconut source)



        if _coconut_match_check_10 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def combineSrcSpans', _coconut_match_args, _coconut_match_kwargs)  #191 (line in Coconut source)




def _start(span: SrcSpan) -> (_coconut.typing.Tuple[int, int]):  #204 (line in Coconut source)
    return (startRow(span), startCol(span))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #204 (line in Coconut source)


def _end(span: SrcSpan) -> (_coconut.typing.Tuple[int, int]):  #207 (line in Coconut source)
    return (endRow(span), endCol(span))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #207 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def startRow(span: SrcSpan) -> int:  #210 (line in Coconut source)
        """
    startRow :: SrcSpan -> Int
    """  #210 (line in Coconut source)

        if _coconut.isinstance(span, SpanEmpty):  #215 (line in Coconut source)
            return error("startRow called on empty span")  #215 (line in Coconut source)
        return span[1]  #216 (line in Coconut source)


else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('0 span', {"span": 'SrcSpan', "return": 'int'})  #210 (line in Coconut source)
    def startRow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """
    startRow :: SrcSpan -> Int
    """  #210 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        if not _coconut_match_check_11:  #215 (line in Coconut source)
            if _coconut_match_args_len == 1:  #215 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, SpanEmpty):  #215 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_57, SpanEmpty, 'SpanEmpty', 0)  #215 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_11 = True  #215 (line in Coconut source)
            if _coconut_match_check_11:  #215 (line in Coconut source)

                return _coconut_tail_call_of(error)("startRow called on empty span")  #215 (line in Coconut source)

        if not _coconut_match_check_11:  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("span" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("span")  #216 (line in Coconut source)
                _coconut_match_set_name_span = _coconut_match_temp_59  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_11 = True  #216 (line in Coconut source)
            if _coconut_match_check_11:  #216 (line in Coconut source)
                span = _coconut_match_set_name_span  #216 (line in Coconut source)

                return span[1]  #216 (line in Coconut source)



        if _coconut_match_check_11 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def startRow', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




if TYPE_CHECKING:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def startCol(span: SrcSpan) -> int:  #219 (line in Coconut source)
        """
    startCol :: SrcSpan -> Int
    """  #219 (line in Coconut source)

        if _coconut.isinstance(span, SpanEmpty):  #224 (line in Coconut source)
            return error("startCol called on empty span")  #224 (line in Coconut source)
        return span[2]  #225 (line in Coconut source)


else:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    @_coconut_match_params('0 span', {"span": 'SrcSpan', "return": 'int'})  #219 (line in Coconut source)
    def startCol(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)
        """
    startCol :: SrcSpan -> Int
    """  #219 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        if not _coconut_match_check_12:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, SpanEmpty):  #224 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, SpanEmpty, 'SpanEmpty', 0)  #224 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_12 = True  #224 (line in Coconut source)
            if _coconut_match_check_12:  #224 (line in Coconut source)

                return _coconut_tail_call_of(error)("startCol called on empty span")  #224 (line in Coconut source)

        if not _coconut_match_check_12:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("span" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("span")  #225 (line in Coconut source)
                _coconut_match_set_name_span = _coconut_match_temp_62  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_12 = True  #225 (line in Coconut source)
            if _coconut_match_check_12:  #225 (line in Coconut source)
                span = _coconut_match_set_name_span  #225 (line in Coconut source)

                return span[2]  #225 (line in Coconut source)



        if _coconut_match_check_12 is False:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def startCol', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)




if TYPE_CHECKING:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    def endRow(span: SrcSpan) -> int:  #228 (line in Coconut source)
        """
    endRow :: SrcSpan -> Int
    """  #228 (line in Coconut source)

        if _coconut.isinstance(span, SpanEmpty):  #233 (line in Coconut source)
            return error("endRow called on empty span")  #233 (line in Coconut source)
        if _coconut.isinstance(span, SpanMultiLine):  #234 (line in Coconut source)
            row = span.span_end_row  #234 (line in Coconut source)
            return row  #234 (line in Coconut source)
        return span[1]  #235 (line in Coconut source)


else:  #228 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    @_coconut_match_params('0 span', {"span": 'SrcSpan', "return": 'int'})  #228 (line in Coconut source)
    def endRow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
        """
    endRow :: SrcSpan -> Int
    """  #228 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #228 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        if not _coconut_match_check_13:  #233 (line in Coconut source)
            if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, SpanEmpty):  #233 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_data_fields(_coconut_match_temp_63, SpanEmpty, 'SpanEmpty', 0)  #233 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_13 = True  #233 (line in Coconut source)
            if _coconut_match_check_13:  #233 (line in Coconut source)

                return _coconut_tail_call_of(error)("endRow called on empty span")  #233 (line in Coconut source)

        if not _coconut_match_check_13:  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, SpanMultiLine):  #234 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_65, SpanMultiLine, 'SpanMultiLine', 5)  #234 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_66[3]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_13 = True  #234 (line in Coconut source)
            if _coconut_match_check_13:  #234 (line in Coconut source)
                row = _coconut_match_set_name_row  #234 (line in Coconut source)

                return row  #234 (line in Coconut source)

        if not _coconut_match_check_13:  #235 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("span" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("span")  #235 (line in Coconut source)
                _coconut_match_set_name_span = _coconut_match_temp_67  #235 (line in Coconut source)
                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                    _coconut_match_check_13 = True  #235 (line in Coconut source)
            if _coconut_match_check_13:  #235 (line in Coconut source)
                span = _coconut_match_set_name_span  #235 (line in Coconut source)

                return span[1]  #235 (line in Coconut source)



        if _coconut_match_check_13 is False:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endRow', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)




if TYPE_CHECKING:  #238 (line in Coconut source)
    @_coconut_tco  #238 (line in Coconut source)
    def endCol(span: SrcSpan) -> int:  #238 (line in Coconut source)
        """
    endCol :: SrcSpan -> Int
    """  #238 (line in Coconut source)

        if _coconut.isinstance(span, SpanEmpty):  #243 (line in Coconut source)
            return error("endCol called on empty span")  #243 (line in Coconut source)
        return span[-1]  #244 (line in Coconut source)


else:  #238 (line in Coconut source)
    @_coconut_tco  #238 (line in Coconut source)
    @_coconut_match_params('0 span', {"span": 'SrcSpan', "return": 'int'})  #238 (line in Coconut source)
    def endCol(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #238 (line in Coconut source)
        """
    endCol :: SrcSpan -> Int
    """  #238 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #238 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #238 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #238 (line in Coconut source)
        if not _coconut_match_check_14:  #243 (line in Coconut source)
            if _coconut_match_args_len == 1:  #243 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, SpanEmpty):  #243 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_data_fields(_coconut_match_temp_68, SpanEmpty, 'SpanEmpty', 0)  #243 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_14 = True  #243 (line in Coconut source)
            if _coconut_match_check_14:  #243 (line in Coconut source)

                return _coconut_tail_call_of(error)("endCol called on empty span")  #243 (line in Coconut source)

        if not _coconut_match_check_14:  #244 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("span" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("span")  #244 (line in Coconut source)
                _coconut_match_set_name_span = _coconut_match_temp_70  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_14 = True  #244 (line in Coconut source)
            if _coconut_match_check_14:  #244 (line in Coconut source)
                span = _coconut_match_set_name_span  #244 (line in Coconut source)

                return span[-1]  #244 (line in Coconut source)



        if _coconut_match_check_14 is False:  #238 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def endCol', _coconut_match_args, _coconut_match_kwargs)  #238 (line in Coconut source)




__all__ = [  #247 (line in Coconut source)
    "SpanEmpty",  #248 (line in Coconut source)
    "NoLocation",  #249 (line in Coconut source)
    "combineSrcSpans",  #250 (line in Coconut source)
    "decColumn",  #251 (line in Coconut source)
    "endCol",  #252 (line in Coconut source)
    "endRow",  #253 (line in Coconut source)
    "getSpan",  #254 (line in Coconut source)
    "incColumn",  #255 (line in Coconut source)
    "incLine",  #256 (line in Coconut source)
    "incTab",  #257 (line in Coconut source)
    "initialSrcLocation",  #258 (line in Coconut source)
    "mkSrcSpan",  #259 (line in Coconut source)
    "Sloc",  #260 (line in Coconut source)
    "SpanCoLinear",  #261 (line in Coconut source)
    "SpanMultiLine",  #262 (line in Coconut source)
    "spanning",  #263 (line in Coconut source)
    "SpanPoint",  #264 (line in Coconut source)
    "spanStartPoint",  #265 (line in Coconut source)
    "SrcLocation",  #266 (line in Coconut source)
    "SrcSpan",  #267 (line in Coconut source)
    "startCol",  #268 (line in Coconut source)
    "startRow"]  #269 (line in Coconut source)

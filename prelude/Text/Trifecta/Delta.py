#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x11dfd8ac

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Trifecta/Delta.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Trifecta.Delta: places in a text, as how far they are from its start.

They count columns, as one sees them, and bytes (of UTF-8). Two places are the
same if they're as many bytes from the start.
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.operators import _coconut_op_U3c_U3e  #10 (line in Coconut source)
from prelude.Prettyprinter import Doc  #11 (line in Coconut source)
from prelude.Prettyprinter import annotate  #11 (line in Coconut source)
from prelude.Prettyprinter import pretty  #11 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import bold  #12 (line in Coconut source)


class _coconut_union_Delta(_coconut.union_base):  #15 (line in Coconut source)
    """
    data Delta
      = Columns Int64 Int64                            -- columns and bytes
      | Tab Int64 Int64 Int64                          -- columns before and after a tab, and bytes
      | Lines Int64 Int64 Int64 Int64                  -- lines, columns, bytes, and the line's bytes
      | Directed ByteString Int64 Int64 Int64 Int64    -- the same, in a file
    -- <> goes on from one place by another
    """  #23 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Columns], _coconut.typing.Type[Tab], _coconut.typing.Type[Lines], _coconut.typing.Type[Directed]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Delta]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('Columns', 'Tab', 'Lines', 'Directed')  #15 (line in Coconut source)

    def __eq__(self: Delta, other: T.Any) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)
        return (_coconut.isinstance)(other, Delta) and bytes_(self) == bytes_(other)  #31 (line in Coconut source)


    def __lt__(self: Delta, other: Delta) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #33 (line in Coconut source)
        return bytes_(self) < bytes_(other)  #33 (line in Coconut source)


    def __le__(self: Delta, other: Delta) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)
        return bytes_(self) <= bytes_(other)  #35 (line in Coconut source)


    def __gt__(self: Delta, other: Delta) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)
        return bytes_(self) > bytes_(other)  #37 (line in Coconut source)


    def __ge__(self: Delta, other: Delta) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)
        return bytes_(self) >= bytes_(other)  #39 (line in Coconut source)


    def __hash__(self: Delta) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
        return hash(bytes_(self))  #41 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __mempty__() -> Delta:  #44 (line in Coconut source)
        return Columns(0, 0)  #44 (line in Coconut source)


    if TYPE_CHECKING:  #46 (line in Coconut source)
        @_coconut_tco  #46 (line in Coconut source)
        def __mappend__(self: Delta, other: Delta) -> Delta:  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #46 (line in Coconut source)
                if _coconut.isinstance(self, Directed):  #46 (line in Coconut source)
                    if _coconut.isinstance(other, Directed) or _coconut.isinstance(other, Lines) or _coconut.isinstance(other, Columns) or _coconut.isinstance(other, Tab):  #46 (line in Coconut source)
                        pass  #46 (line in Coconut source)
                    else:  #46 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #46 (line in Coconut source)
                elif _coconut.isinstance(self, Lines):  #46 (line in Coconut source)
                    _coconut.match_unhandled(self)  #46 (line in Coconut source)
                    if _coconut.isinstance(other, Directed) or _coconut.isinstance(other, Lines) or _coconut.isinstance(other, Columns) or _coconut.isinstance(other, Tab):  #46 (line in Coconut source)
                        pass  #46 (line in Coconut source)
                    else:  #46 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #46 (line in Coconut source)
                elif _coconut.isinstance(self, Columns):  #46 (line in Coconut source)
                    _coconut.match_unhandled(self)  #46 (line in Coconut source)
                    if _coconut.isinstance(other, Directed) or _coconut.isinstance(other, Lines) or _coconut.isinstance(other, Columns) or _coconut.isinstance(other, Tab):  #46 (line in Coconut source)
                        pass  #46 (line in Coconut source)
                    else:  #46 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #46 (line in Coconut source)
                elif _coconut.isinstance(self, Tab):  #46 (line in Coconut source)
                    _coconut.match_unhandled(self)  #46 (line in Coconut source)
                    if _coconut.isinstance(other, Directed) or _coconut.isinstance(other, Lines) or _coconut.isinstance(other, Columns) or _coconut.isinstance(other, Tab):  #46 (line in Coconut source)
                        pass  #46 (line in Coconut source)
                    else:  #46 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #46 (line in Coconut source)
                else:  #46 (line in Coconut source)
                    _coconut.match_unhandled(self)  #46 (line in Coconut source)
                    if _coconut.isinstance(other, Directed) or _coconut.isinstance(other, Lines) or _coconut.isinstance(other, Columns) or _coconut.isinstance(other, Tab):  #46 (line in Coconut source)
                        pass  #46 (line in Coconut source)
                    else:  #46 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #46 (line in Coconut source)
            if _coconut.isinstance(self, Directed) and _coconut.isinstance(other, Directed):  #48 (line in Coconut source)
                _coconut_case_file_0 = self.file  #48 (line in Coconut source)
                _coconut_case_n_0 = self.lines  #49 (line in Coconut source)
                _coconut_case_c_0 = self.columns  #49 (line in Coconut source)
                _coconut_case_t_0 = self.size  #49 (line in Coconut source)
                _coconut_case_a_0 = self.lineSize  #49 (line in Coconut source)
                _coconut_case_there_0 = other  #49 (line in Coconut source)
                return (_coconut_case_there_0._replace(size=_coconut_case_t_0 + _coconut_case_there_0.size))  #49 (line in Coconut source)
            if _coconut.isinstance(other, Directed):  #51 (line in Coconut source)
                _coconut_case_here_0 = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_case_there_1 = other  #52 (line in Coconut source)
                return (_coconut_case_there_1._replace(size=bytes_(_coconut_case_here_0) + _coconut_case_there_1.size))  #52 (line in Coconut source)
            if _coconut.isinstance(self, Directed) and _coconut.isinstance(other, Lines):  #54 (line in Coconut source)
                _coconut_case_file_1 = self.file  #54 (line in Coconut source)
                _coconut_case_n_1 = self.lines  #54 (line in Coconut source)
                _coconut_case_t_1 = self.size  #54 (line in Coconut source)
                _coconut_case_m_0 = other.lines  #54 (line in Coconut source)
                _coconut_case_d_0 = other.columns  #54 (line in Coconut source)
                _coconut_case_u_0 = other.size  #54 (line in Coconut source)
                _coconut_case_b_0 = other.lineSize  #54 (line in Coconut source)
                return (Directed(_coconut_case_file_1, _coconut_case_n_1 + _coconut_case_m_0, _coconut_case_d_0, _coconut_case_t_1 + _coconut_case_u_0, _coconut_case_b_0))  #54 (line in Coconut source)
            if _coconut.isinstance(self, Lines) and _coconut.isinstance(other, Lines):  #57 (line in Coconut source)
                _coconut_case_n_2 = self.lines  #57 (line in Coconut source)
                _coconut_case_t_2 = self.size  #57 (line in Coconut source)
                _coconut_case_m_1 = other.lines  #57 (line in Coconut source)
                _coconut_case_d_1 = other.columns  #57 (line in Coconut source)
                _coconut_case_u_1 = other.size  #57 (line in Coconut source)
                _coconut_case_b_1 = other.lineSize  #57 (line in Coconut source)
                return Lines(_coconut_case_n_2 + _coconut_case_m_1, _coconut_case_d_1, _coconut_case_t_2 + _coconut_case_u_1, _coconut_case_b_1)  #57 (line in Coconut source)
            if _coconut.isinstance(other, Lines):  #58 (line in Coconut source)
                _coconut_case_here_1 = _coconut_sentinel  #58 (line in Coconut source)
                _coconut_case_m_2 = other.lines  #58 (line in Coconut source)
                _coconut_case_d_2 = other.columns  #58 (line in Coconut source)
                _coconut_case_u_2 = other.size  #58 (line in Coconut source)
                _coconut_case_b_2 = other.lineSize  #58 (line in Coconut source)
                return Lines(_coconut_case_m_2, _coconut_case_d_2, bytes_(_coconut_case_here_1) + _coconut_case_u_2, _coconut_case_b_2)  #58 (line in Coconut source)
            if _coconut.isinstance(self, Columns) and _coconut.isinstance(other, Columns):  #59 (line in Coconut source)
                _coconut_case_c_1 = self.columns  #59 (line in Coconut source)
                _coconut_case_a_1 = self.size  #59 (line in Coconut source)
                _coconut_case_d_3 = other.columns  #59 (line in Coconut source)
                _coconut_case_b_3 = other.size  #59 (line in Coconut source)
                return Columns(_coconut_case_c_1 + _coconut_case_d_3, _coconut_case_a_1 + _coconut_case_b_3)  #59 (line in Coconut source)
            if _coconut.isinstance(self, Columns) and _coconut.isinstance(other, Tab):  #60 (line in Coconut source)
                _coconut_case_c_2 = self.columns  #60 (line in Coconut source)
                _coconut_case_a_2 = self.size  #60 (line in Coconut source)
                _coconut_case_x_0 = other.before  #60 (line in Coconut source)
                _coconut_case_y_0 = other.after  #60 (line in Coconut source)
                _coconut_case_b_4 = other.size  #60 (line in Coconut source)
                return Tab(_coconut_case_c_2 + _coconut_case_x_0, _coconut_case_y_0, _coconut_case_a_2 + _coconut_case_b_4)  #60 (line in Coconut source)
            if _coconut.isinstance(self, Tab) and _coconut.isinstance(other, Columns):  #61 (line in Coconut source)
                _coconut_case_x_1 = self.before  #61 (line in Coconut source)
                _coconut_case_y_1 = self.after  #61 (line in Coconut source)
                _coconut_case_a_3 = self.size  #61 (line in Coconut source)
                _coconut_case_d_4 = other.columns  #61 (line in Coconut source)
                _coconut_case_b_5 = other.size  #61 (line in Coconut source)
                return Tab(_coconut_case_x_1, _coconut_case_y_1 + _coconut_case_d_4, _coconut_case_a_3 + _coconut_case_b_5)  #61 (line in Coconut source)
            if _coconut.isinstance(self, Tab) and _coconut.isinstance(other, Tab):  #62 (line in Coconut source)
                _coconut_case_x_2 = self.before  #62 (line in Coconut source)
                _coconut_case_y_2 = self.after  #62 (line in Coconut source)
                _coconut_case_a_4 = self.size  #62 (line in Coconut source)
                x2 = other.before  #62 (line in Coconut source)
                y2 = other.after  #62 (line in Coconut source)
                _coconut_case_b_6 = other.size  #62 (line in Coconut source)
                return Tab(_coconut_case_x_2, nextTab(_coconut_case_y_2 + x2) + y2, _coconut_case_a_4 + _coconut_case_b_6)  #62 (line in Coconut source)
            if _coconut.isinstance(other, Columns):  #63 (line in Coconut source)
                _coconut_case_here_2 = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_case_d_5 = other.columns  #63 (line in Coconut source)
                _coconut_case_b_7 = other.size  #63 (line in Coconut source)
                return _further(_coconut_case_here_2, column(_coconut_case_here_2) + _coconut_case_d_5, _coconut_case_b_7)  #63 (line in Coconut source)
            if _coconut.isinstance(other, Tab):  #64 (line in Coconut source)
                _coconut_case_here_3 = _coconut_sentinel  #64 (line in Coconut source)
                _coconut_case_x_3 = other.before  #65 (line in Coconut source)
                _coconut_case_y_3 = other.after  #65 (line in Coconut source)
                _coconut_case_b_8 = other.size  #65 (line in Coconut source)
                return (_further(_coconut_case_here_3, nextTab(column(_coconut_case_here_3) + _coconut_case_x_3) + _coconut_case_y_3, _coconut_case_b_8))  #65 (line in Coconut source)


            raise _coconut.NotImplementedError  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        @_coconut_tco  #46 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Delta', "return": 'Delta'}, classdict=_coconut.locals())  #46 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #46 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #46 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("there" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #48 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("there")  #48 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_0, Directed)) and (_coconut.isinstance(_coconut_match_temp_1, Directed)):  #48 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Directed and _coconut.len(_coconut_match_temp_0) == 5 else _coconut_match_data_fields(_coconut_match_temp_0, Directed, 'Directed', 5)  #48 (line in Coconut source)
                        _coconut_match_set_name_there = _coconut_match_temp_1  #48 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Directed and _coconut.len(_coconut_match_temp_1) == 5 else _coconut_match_data_fields(_coconut_match_temp_1, Directed, 'Directed', 5)  #48 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #48 (line in Coconut source)
                            _coconut_match_set_name_file = _coconut_match_temp_2[0]  #48 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_2[1]  #48 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_2[2]  #48 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_2[3]  #48 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_2[4]  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    file = _coconut_match_set_name_file  #48 (line in Coconut source)
                    n = _coconut_match_set_name_n  #48 (line in Coconut source)
                    c = _coconut_match_set_name_c  #48 (line in Coconut source)
                    t = _coconut_match_set_name_t  #48 (line in Coconut source)
                    a = _coconut_match_set_name_a  #48 (line in Coconut source)
                    there = _coconut_match_set_name_there  #48 (line in Coconut source)

                    return _coconut_tail_call_of(there._replace)(size=t + there.size)  #49 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("here" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("there" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("here")  #51 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("there")  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Directed):  #51 (line in Coconut source)
                        _coconut_match_set_name_here = _coconut_match_temp_4  #51 (line in Coconut source)
                        _coconut_match_set_name_there = _coconut_match_temp_5  #51 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Directed and _coconut.len(_coconut_match_temp_5) == 5 else _coconut_match_data_fields(_coconut_match_temp_5, Directed, 'Directed', 5)  #51 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    here = _coconut_match_set_name_here  #51 (line in Coconut source)
                    there = _coconut_match_set_name_there  #51 (line in Coconut source)

                    return _coconut_tail_call_of(there._replace)(size=bytes_(here) + there.size)  #52 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
                if _coconut_match_args_len == 2:  #54 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #54 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_7, Directed)) and (_coconut.isinstance(_coconut_match_temp_8, Lines)):  #54 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Directed and _coconut.len(_coconut_match_temp_7) == 5 else _coconut_match_data_fields(_coconut_match_temp_7, Directed, 'Directed', 5)  #54 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Lines and _coconut.len(_coconut_match_temp_8) == 4 else _coconut_match_data_fields(_coconut_match_temp_8, Lines, 'Lines', 4)  #54 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #54 (line in Coconut source)
                            _coconut_match_set_name_file = _coconut_match_temp_9[0]  #54 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_9[1]  #54 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_9[3]  #54 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_10[0]  #54 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_10[1]  #54 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_10[2]  #54 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_10[3]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    file = _coconut_match_set_name_file  #54 (line in Coconut source)
                    n = _coconut_match_set_name_n  #54 (line in Coconut source)
                    t = _coconut_match_set_name_t  #54 (line in Coconut source)
                    m = _coconut_match_set_name_m  #54 (line in Coconut source)
                    d = _coconut_match_set_name_d  #54 (line in Coconut source)
                    u = _coconut_match_set_name_u  #54 (line in Coconut source)
                    b = _coconut_match_set_name_b  #54 (line in Coconut source)

                    return (Directed(file, n + m, d, t + u, b))  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 2:  #57 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #57 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_11, Lines)) and (_coconut.isinstance(_coconut_match_temp_12, Lines)):  #57 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Lines and _coconut.len(_coconut_match_temp_11) == 4 else _coconut_match_data_fields(_coconut_match_temp_11, Lines, 'Lines', 4)  #57 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Lines and _coconut.len(_coconut_match_temp_12) == 4 else _coconut_match_data_fields(_coconut_match_temp_12, Lines, 'Lines', 4)  #57 (line in Coconut source)
                        if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_14 is not None):  #57 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_13[0]  #57 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_13[2]  #57 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_14[0]  #57 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_14[1]  #57 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_14[2]  #57 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_14[3]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    n = _coconut_match_set_name_n  #57 (line in Coconut source)
                    t = _coconut_match_set_name_t  #57 (line in Coconut source)
                    m = _coconut_match_set_name_m  #57 (line in Coconut source)
                    d = _coconut_match_set_name_d  #57 (line in Coconut source)
                    u = _coconut_match_set_name_u  #57 (line in Coconut source)
                    b = _coconut_match_set_name_b  #57 (line in Coconut source)

                    return Lines(n + m, d, t + u, b)  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("here" not in _coconut_match_kwargs):  #58 (line in Coconut source)
                    _coconut_match_set_name_here = _coconut_match_args[0]  #58 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #58 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Lines):  #58 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Lines and _coconut.len(_coconut_match_temp_15) == 4 else _coconut_match_data_fields(_coconut_match_temp_15, Lines, 'Lines', 4)  #58 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #58 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_16[0]  #58 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_16[1]  #58 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_16[2]  #58 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_16[3]  #58 (line in Coconut source)
                            if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                _coconut_match_check_0 = True  #58 (line in Coconut source)
                if _coconut_match_check_0:  #58 (line in Coconut source)
                    here = _coconut_match_set_name_here  #58 (line in Coconut source)
                    m = _coconut_match_set_name_m  #58 (line in Coconut source)
                    d = _coconut_match_set_name_d  #58 (line in Coconut source)
                    u = _coconut_match_set_name_u  #58 (line in Coconut source)
                    b = _coconut_match_set_name_b  #58 (line in Coconut source)

                    return Lines(m, d, bytes_(here) + u, b)  #58 (line in Coconut source)

            if not _coconut_match_check_0:  #59 (line in Coconut source)
                if not TYPE_CHECKING:  #59 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Columns)) if _coconut_match_args_len == 2 else False  #59 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #59 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #59 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0]  #59 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[1]  #59 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, Columns))) and (_coconut.isinstance(_coconut_match_temp_18, Columns)):  #59 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Columns and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, Columns, 'Columns', 2)  #59 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Columns and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, Columns, 'Columns', 2)  #59 (line in Coconut source)
                            if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #59 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_19[0]  #59 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_19[1]  #59 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_20[0]  #59 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_20[1]  #59 (line in Coconut source)
                                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                    _coconut_match_check_0 = True  #59 (line in Coconut source)
                    if _coconut_match_check_0:  #59 (line in Coconut source)
                        c = _coconut_match_set_name_c  #59 (line in Coconut source)
                        a = _coconut_match_set_name_a  #59 (line in Coconut source)
                        d = _coconut_match_set_name_d  #59 (line in Coconut source)
                        b = _coconut_match_set_name_b  #59 (line in Coconut source)

                        return Columns(c + d, a + b)  #59 (line in Coconut source)

            if not _coconut_match_check_0:  #60 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #60 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #60 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_args[0]  #60 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[1]  #60 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, Columns))) and (_coconut.isinstance(_coconut_match_temp_22, Tab)):  #60 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Columns and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Columns, 'Columns', 2)  #60 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Tab and _coconut.len(_coconut_match_temp_22) == 3 else _coconut_match_data_fields(_coconut_match_temp_22, Tab, 'Tab', 3)  #60 (line in Coconut source)
                            if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #60 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_23[0]  #60 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_23[1]  #60 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_24[0]  #60 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_24[1]  #60 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_24[2]  #60 (line in Coconut source)
                                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                    _coconut_match_check_0 = True  #60 (line in Coconut source)
                    if _coconut_match_check_0:  #60 (line in Coconut source)
                        c = _coconut_match_set_name_c  #60 (line in Coconut source)
                        a = _coconut_match_set_name_a  #60 (line in Coconut source)
                        x = _coconut_match_set_name_x  #60 (line in Coconut source)
                        y = _coconut_match_set_name_y  #60 (line in Coconut source)
                        b = _coconut_match_set_name_b  #60 (line in Coconut source)

                        return Tab(c + x, y, a + b)  #60 (line in Coconut source)

            if not _coconut_match_check_0:  #61 (line in Coconut source)
                if not TYPE_CHECKING:  #61 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Tab)) if _coconut_match_args_len == 2 else False  #61 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #61 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #61 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_args[0]  #61 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[1]  #61 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_25, Tab))) and (_coconut.isinstance(_coconut_match_temp_26, Columns)):  #61 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Tab and _coconut.len(_coconut_match_temp_25) == 3 else _coconut_match_data_fields(_coconut_match_temp_25, Tab, 'Tab', 3)  #61 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Columns and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, Columns, 'Columns', 2)  #61 (line in Coconut source)
                            if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_28 is not None):  #61 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_27[0]  #61 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_27[1]  #61 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_27[2]  #61 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_28[0]  #61 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_28[1]  #61 (line in Coconut source)
                                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                    _coconut_match_check_0 = True  #61 (line in Coconut source)
                    if _coconut_match_check_0:  #61 (line in Coconut source)
                        x = _coconut_match_set_name_x  #61 (line in Coconut source)
                        y = _coconut_match_set_name_y  #61 (line in Coconut source)
                        a = _coconut_match_set_name_a  #61 (line in Coconut source)
                        d = _coconut_match_set_name_d  #61 (line in Coconut source)
                        b = _coconut_match_set_name_b  #61 (line in Coconut source)

                        return Tab(x, y + d, a + b)  #61 (line in Coconut source)

            if not _coconut_match_check_0:  #62 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #62 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #62 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_args[0]  #62 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_args[1]  #62 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_29, Tab))) and (_coconut.isinstance(_coconut_match_temp_30, Tab)):  #62 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Tab and _coconut.len(_coconut_match_temp_29) == 3 else _coconut_match_data_fields(_coconut_match_temp_29, Tab, 'Tab', 3)  #62 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Tab and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, Tab, 'Tab', 3)  #62 (line in Coconut source)
                            if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_32 is not None):  #62 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_31[0]  #62 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_31[1]  #62 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_31[2]  #62 (line in Coconut source)
                                _coconut_match_set_name_x2 = _coconut_match_temp_32[0]  #62 (line in Coconut source)
                                _coconut_match_set_name_y2 = _coconut_match_temp_32[1]  #62 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_32[2]  #62 (line in Coconut source)
                                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                    _coconut_match_check_0 = True  #62 (line in Coconut source)
                    if _coconut_match_check_0:  #62 (line in Coconut source)
                        x = _coconut_match_set_name_x  #62 (line in Coconut source)
                        y = _coconut_match_set_name_y  #62 (line in Coconut source)
                        a = _coconut_match_set_name_a  #62 (line in Coconut source)
                        x2 = _coconut_match_set_name_x2  #62 (line in Coconut source)
                        y2 = _coconut_match_set_name_y2  #62 (line in Coconut source)
                        b = _coconut_match_set_name_b  #62 (line in Coconut source)

                        return Tab(x, nextTab(y + x2) + y2, a + b)  #62 (line in Coconut source)

            if not _coconut_match_check_0:  #63 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("here" not in _coconut_match_kwargs):  #63 (line in Coconut source)
                    _coconut_match_set_name_here = _coconut_match_args[0]  #63 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, Columns):  #63 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Columns and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, Columns, 'Columns', 2)  #63 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #63 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_34[0]  #63 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_34[1]  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_0 = True  #63 (line in Coconut source)
                if _coconut_match_check_0:  #63 (line in Coconut source)
                    here = _coconut_match_set_name_here  #63 (line in Coconut source)
                    d = _coconut_match_set_name_d  #63 (line in Coconut source)
                    b = _coconut_match_set_name_b  #63 (line in Coconut source)

                    return _coconut_tail_call_of(_further)(here, column(here) + d, b)  #63 (line in Coconut source)

            if not _coconut_match_check_0:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("here" not in _coconut_match_kwargs):  #64 (line in Coconut source)
                    _coconut_match_set_name_here = _coconut_match_args[0]  #64 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, Tab):  #64 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Tab and _coconut.len(_coconut_match_temp_35) == 3 else _coconut_match_data_fields(_coconut_match_temp_35, Tab, 'Tab', 3)  #64 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #64 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_36[0]  #64 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_36[1]  #64 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_36[2]  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    here = _coconut_match_set_name_here  #64 (line in Coconut source)
                    x = _coconut_match_set_name_x  #64 (line in Coconut source)
                    y = _coconut_match_set_name_y  #64 (line in Coconut source)
                    b = _coconut_match_set_name_b  #64 (line in Coconut source)

                    return _coconut_tail_call_of(_further)(here, nextTab(column(here) + x) + y, b)  #65 (line in Coconut source)



            if _coconut_match_check_0 is False:  #46 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #15 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Delta = _coconut.class_named(_coconut_py_str('Delta'))(_coconut_union_Delta)  #15 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_Columns(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Columns", [("columns", 'int'), ("size", 'int')])):  #24 (line in Coconut source)
        pass  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_data_fields_Columns = _coconut.NamedTuple("Columns", [("columns", 'int'), ("size", 'int')])  #24 (line in Coconut source)
class Columns(_coconut_union_Delta, _coconut_data_fields_Columns, _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('columns', 'size')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        columns: int  #24 (line in Coconut source)
        size: int  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (columns, size,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('columns', 'size'))  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_Tab(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Tab", [("before", 'int'), ("after", 'int'), ("size", 'int')])):  #25 (line in Coconut source)
        pass  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_data_fields_Tab = _coconut.NamedTuple("Tab", [("before", 'int'), ("after", 'int'), ("size", 'int')])  #25 (line in Coconut source)
class Tab(_coconut_union_Delta, _coconut_data_fields_Tab, _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('before', 'after', 'size')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        before: int  #25 (line in Coconut source)
        after: int  #25 (line in Coconut source)
        size: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (before, after, size,) = _coconut.data_field_getters(3)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('before', 'after', 'size'))  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_Lines(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Lines", [("lines", 'int'), ("columns", 'int'), ("size", 'int'), ("lineSize", 'int')])):  #26 (line in Coconut source)
        pass  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_data_fields_Lines = _coconut.NamedTuple("Lines", [("lines", 'int'), ("columns", 'int'), ("size", 'int'), ("lineSize", 'int')])  #26 (line in Coconut source)
class Lines(_coconut_union_Delta, _coconut_data_fields_Lines, _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('lines', 'columns', 'size', 'lineSize')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        lines: int  #26 (line in Coconut source)
        columns: int  #26 (line in Coconut source)
        size: int  #26 (line in Coconut source)
        lineSize: int  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lines, columns, size, lineSize,) = _coconut.data_field_getters(4)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lines', 'columns', 'size', 'lineSize'))  #26 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_Directed(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Directed", [("file", 'str'), ("lines", 'int'), ("columns", 'int'), ("size", 'int'), ("lineSize", 'int')])):  #27 (line in Coconut source)
        pass  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_data_fields_Directed = _coconut.NamedTuple("Directed", [("file", 'str'), ("lines", 'int'), ("columns", 'int'), ("size", 'int'), ("lineSize", 'int')])  #27 (line in Coconut source)
class Directed(_coconut_union_Delta, _coconut_data_fields_Directed, _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('file', 'lines', 'columns', 'size', 'lineSize')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        file: str  #27 (line in Coconut source)
        lines: int  #27 (line in Coconut source)
        columns: int  #27 (line in Coconut source)
        size: int  #27 (line in Coconut source)
        lineSize: int  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (file, lines, columns, size, lineSize,) = _coconut.data_field_getters(5)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('file', 'lines', 'columns', 'size', 'lineSize'))  #27 (line in Coconut source)

if TYPE_CHECKING:  #15 (line in Coconut source)
    Delta: _coconut.typing.TypeAlias = Columns | Tab | Lines | Directed  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_Delta.__union_variants__ = (Columns, Tab, Lines, Directed)  #15 (line in Coconut source)
    _coconut_union_Delta.__union__ = _coconut_union_Delta  #15 (line in Coconut source)
    Delta = _coconut_union_Delta  #15 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def _further(here: T.Any, columns: int, size: int) -> Delta:  #69 (line in Coconut source)
    """A place further on in the same line."""  #70 (line in Coconut source)
    return _coconut_tail_call_of(here._replace)(columns=columns, size=here.size + size, lineSize=here.lineSize + size)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_further)  #69 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def bytes_(x: T.Any) -> int:  #74 (line in Coconut source)
        """
    bytes :: HasBytes t => t -> Int64
    """  #74 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Delta, _coconut.typing.cast(Delta, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #79 (line in Coconut source)
            _coconut_case_x_4 = x  #79 (line in Coconut source)
            return T.cast(T.Any, _coconut_case_x_4).size  #79 (line in Coconut source)
        if _coconut.isinstance(x, str):  #80 (line in Coconut source)
            _coconut_case_x_5 = x  #81 (line in Coconut source)
            return (len(_coconut_case_x_5) if _coconut_case_x_5.isascii() else len(_coconut_case_x_5.encode("utf-8", "replace")))  #81 (line in Coconut source)
        if _coconut.isinstance(x, bytes):  #83 (line in Coconut source)
            _coconut_case_x_6 = x  #83 (line in Coconut source)
            return len(_coconut_case_x_6)  #83 (line in Coconut source)
        return bytes_(delta(x))  #84 (line in Coconut source)


else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'int'})  #74 (line in Coconut source)
    def bytes_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """
    bytes :: HasBytes t => t -> Int64
    """  #74 (line in Coconut source)
        while True:  #74 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #74 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
            if not _coconut_match_check_1:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_37, Delta):  #79 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_1 = True  #79 (line in Coconut source)
                if _coconut_match_check_1:  #79 (line in Coconut source)
                    x = _coconut_match_set_name_x  #79 (line in Coconut source)

                    return T.cast(T.Any, x).size  #79 (line in Coconut source)

            if not _coconut_match_check_1:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #80 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_38, str):  #80 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_38  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_1 = True  #80 (line in Coconut source)
                if _coconut_match_check_1:  #80 (line in Coconut source)
                    x = _coconut_match_set_name_x  #80 (line in Coconut source)

                    return (len(x) if x.isascii() else len(x.encode("utf-8", "replace")))  #81 (line in Coconut source)

            if not _coconut_match_check_1:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #83 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_39, bytes):  #83 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_39  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
                if _coconut_match_check_1:  #83 (line in Coconut source)
                    x = _coconut_match_set_name_x  #83 (line in Coconut source)

                    return len(x)  #83 (line in Coconut source)

            if not _coconut_match_check_1:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #84 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_1 = True  #84 (line in Coconut source)
                if _coconut_match_check_1:  #84 (line in Coconut source)
                    x = _coconut_match_set_name_x  #84 (line in Coconut source)

                    try:  #84 (line in Coconut source)
                        _coconut_tre_check_0 = bytes_ is _coconut_recursive_func_0  #84 (line in Coconut source)
                    except _coconut.NameError:  #84 (line in Coconut source)
                        _coconut_tre_check_0 = False  #84 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #84 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (delta(x),), {}  #84 (line in Coconut source)
                        continue  #84 (line in Coconut source)
                    else:  #84 (line in Coconut source)
                        return _coconut_tail_call_of(bytes_)(delta(x))  #84 (line in Coconut source)




            if _coconut_match_check_1 is False:  #74 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def bytes_', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)
            return None  #74 (line in Coconut source)

    _coconut_recursive_func_0 = bytes_  #74 (line in Coconut source)



if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def delta(x: T.Any) -> Delta:  #87 (line in Coconut source)
        """
    delta :: HasDelta t => t -> Delta
    -- where something is, or how far it goes, for a text
    """  #87 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(Delta, _coconut.typing.cast(Delta, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #93 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #93 (line in Coconut source)
            _coconut_case_x_7 = x  #93 (line in Coconut source)
            return _coconut_case_x_7  #93 (line in Coconut source)
        if _coconut.isinstance(x, bytes):  #94 (line in Coconut source)
            _coconut_case_x_8 = x  #94 (line in Coconut source)
            return delta(_coconut_case_x_8.decode("utf-8", "replace"))  #94 (line in Coconut source)
        if _coconut.isinstance(x, str):  #95 (line in Coconut source)
            _coconut_case_x_9 = x  #96 (line in Coconut source)
            _coconut_where_before_0 = _coconut_case_x_9[:_coconut_case_x_9.rfind("\n") + 1]  #99 (line in Coconut source)
            _coconut_where_after_0 = _coconut_case_x_9[len(_coconut_where_before_0):]  #100 (line in Coconut source)
            _coconut_where_first_0 = _coconut_case_x_9.split("\t")[0]  #101 (line in Coconut source)
            return (reduce((_coconut_op_U3c_U3e), map(_piece, _coconut_iter_getitem(_coconut_case_x_9.split("\t"), _coconut.slice(1, None))), Columns(len(_coconut_where_first_0), bytes_(_coconut_where_first_0))) if  #96 (line in Coconut source)
                not _coconut_where_before_0 else (_coconut_op_U3c_U3e)(Lines(_coconut_case_x_9.count("\n"), 0, bytes_(_coconut_where_before_0), 0), delta(_coconut_where_after_0)))  #97 (line in Coconut source)

        return x.__delta__()  #102 (line in Coconut source)


else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Delta'})  #87 (line in Coconut source)
    def delta(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    delta :: HasDelta t => t -> Delta
    -- where something is, or how far it goes, for a text
    """  #87 (line in Coconut source)
        while True:  #87 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #87 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
            if not _coconut_match_check_2:  #93 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_41, Delta):  #93 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_41  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_2 = True  #93 (line in Coconut source)
                if _coconut_match_check_2:  #93 (line in Coconut source)
                    x = _coconut_match_set_name_x  #93 (line in Coconut source)

                    return x  #93 (line in Coconut source)

            if not _coconut_match_check_2:  #94 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_42, bytes):  #94 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_42  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_2 = True  #94 (line in Coconut source)
                if _coconut_match_check_2:  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)

                    try:  #94 (line in Coconut source)
                        _coconut_tre_check_0 = delta is _coconut_recursive_func_1  #94 (line in Coconut source)
                    except _coconut.NameError:  #94 (line in Coconut source)
                        _coconut_tre_check_0 = False  #94 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #94 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x.decode("utf-8", "replace"),), {}  #94 (line in Coconut source)
                        continue  #94 (line in Coconut source)
                    else:  #94 (line in Coconut source)
                        return _coconut_tail_call_of(delta)(x.decode("utf-8", "replace"))  #94 (line in Coconut source)


            if not _coconut_match_check_2:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_43, str):  #95 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_2 = True  #95 (line in Coconut source)
                if _coconut_match_check_2:  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)

                    _coconut_where_before_0 = x[:x.rfind("\n") + 1]  #99 (line in Coconut source)
                    _coconut_where_after_0 = x[len(_coconut_where_before_0):]  #100 (line in Coconut source)
                    _coconut_where_first_0 = x.split("\t")[0]  #101 (line in Coconut source)
                    if not _coconut_where_before_0:  #96 (line in Coconut source)
                        return reduce((_coconut_op_U3c_U3e), map(_piece, _coconut_iter_getitem(x.split("\t"), _coconut.slice(1, None))), Columns(len(_coconut_where_first_0), bytes_(_coconut_where_first_0)))  #96 (line in Coconut source)
                    return _coconut_tail_call_of((_coconut_op_U3c_U3e))(Lines(x.count("\n"), 0, bytes_(_coconut_where_before_0), 0), delta(_coconut_where_after_0))  #97 (line in Coconut source)


            if not _coconut_match_check_2:  #102 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #102 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44  #102 (line in Coconut source)
                    if not _coconut_match_kwargs:  #102 (line in Coconut source)
                        _coconut_match_check_2 = True  #102 (line in Coconut source)
                if _coconut_match_check_2:  #102 (line in Coconut source)
                    x = _coconut_match_set_name_x  #102 (line in Coconut source)

                    return _coconut_tail_call_of(x.__delta__)()  #102 (line in Coconut source)



            if _coconut_match_check_2 is False:  #87 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def delta', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
            return None  #87 (line in Coconut source)

    _coconut_recursive_func_1 = delta  #87 (line in Coconut source)



def _piece(s: str) -> Delta:  #105 (line in Coconut source)
    return Tab(0, len(s), bytes_(s) + 1)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_piece)  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def prettyDelta(d: Delta) -> Doc:  #108 (line in Coconut source)
    """
    prettyDelta :: Delta -> Doc AnsiStyle
    -- such as (interactive):1:3
    """  #112 (line in Coconut source)
    _coconut_where_source_0, _coconut_where_line_0 = (  #114 (line in Coconut source)
        (d.file, d.lines) if (_coconut.isinstance)(d, Directed)  #115 (line in Coconut source)
        else ("(interactive)", d.lines if (_coconut.isinstance)(d, Lines) else 0))  #116 (line in Coconut source)


    return _coconut_tail_call_of(_joined)([pretty(_coconut_where_source_0), pretty(_coconut_where_line_0 + 1), pretty(column(d) + 1)])  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyDelta)  #108 (line in Coconut source)


def _joined(parts: _coconut.typing.Sequence[Doc]) -> Doc:  #120 (line in Coconut source)
    return reduce(lambda a, b: (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(a, pretty(":")), b), map(_coconut_partial(annotate, bold), parts))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #120 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def column(x: T.Any) -> int:  #124 (line in Coconut source)
        """
    column :: HasDelta t => t -> Int64
    """  #124 (line in Coconut source)

        if _coconut.isinstance(x, Tab):  #129 (line in Coconut source)
            before = x.before  #129 (line in Coconut source)
            after = x.after  #129 (line in Coconut source)
            return nextTab(before) + after  #129 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Delta, _coconut.typing.cast(Delta, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #130 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #130 (line in Coconut source)
            _coconut_case_x_10 = x  #130 (line in Coconut source)
            return T.cast(T.Any, _coconut_case_x_10).columns  #130 (line in Coconut source)
        return column(delta(x))  #131 (line in Coconut source)


else:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'int'})  #124 (line in Coconut source)
    def column(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
        """
    column :: HasDelta t => t -> Int64
    """  #124 (line in Coconut source)
        while True:  #124 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #124 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #124 (line in Coconut source)
            if not _coconut_match_check_3:  #129 (line in Coconut source)
                if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0]  #129 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, Tab):  #129 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Tab and _coconut.len(_coconut_match_temp_45) == 3 else _coconut_match_data_fields(_coconut_match_temp_45, Tab, 'Tab', 3)  #129 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #129 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_46[0]  #129 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_46[1]  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_3 = True  #129 (line in Coconut source)
                if _coconut_match_check_3:  #129 (line in Coconut source)
                    before = _coconut_match_set_name_before  #129 (line in Coconut source)
                    after = _coconut_match_set_name_after  #129 (line in Coconut source)

                    return nextTab(before) + after  #129 (line in Coconut source)

            if not _coconut_match_check_3:  #130 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_47, Delta):  #130 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_47  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_3 = True  #130 (line in Coconut source)
                if _coconut_match_check_3:  #130 (line in Coconut source)
                    x = _coconut_match_set_name_x  #130 (line in Coconut source)

                    return T.cast(T.Any, x).columns  #130 (line in Coconut source)

            if not _coconut_match_check_3:  #131 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_48  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_3 = True  #131 (line in Coconut source)
                if _coconut_match_check_3:  #131 (line in Coconut source)
                    x = _coconut_match_set_name_x  #131 (line in Coconut source)

                    try:  #131 (line in Coconut source)
                        _coconut_tre_check_0 = column is _coconut_recursive_func_2  #131 (line in Coconut source)
                    except _coconut.NameError:  #131 (line in Coconut source)
                        _coconut_tre_check_0 = False  #131 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #131 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (delta(x),), {}  #131 (line in Coconut source)
                        continue  #131 (line in Coconut source)
                    else:  #131 (line in Coconut source)
                        return _coconut_tail_call_of(column)(delta(x))  #131 (line in Coconut source)




            if _coconut_match_check_3 is False:  #124 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def column', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)
            return None  #124 (line in Coconut source)

    _coconut_recursive_func_2 = column  #124 (line in Coconut source)



if TYPE_CHECKING:  #134 (line in Coconut source)
    def columnByte(d: Delta) -> int:  #134 (line in Coconut source)
        """
    columnByte :: Delta -> Int64
    """  #134 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #134 (line in Coconut source)
            if _coconut.isinstance(d, Columns) or _coconut.isinstance(d, Tab) or _coconut.isinstance(d, Lines) or _coconut.isinstance(d, Directed):  #134 (line in Coconut source)
                pass  #134 (line in Coconut source)
            else:  #134 (line in Coconut source)
                _coconut.match_must_be_total(d)  #134 (line in Coconut source)
        if (_coconut.isinstance(d, Columns) or _coconut.isinstance(d, Tab)):  #139 (line in Coconut source)
            _coconut_case_size_0 = _coconut_sentinel  #139 (line in Coconut source)
            return _coconut_case_size_0  #139 (line in Coconut source)
        if (_coconut.isinstance(d, Lines) or _coconut.isinstance(d, Directed)):  #140 (line in Coconut source)
            _coconut_case_size_1 = _coconut_sentinel  #140 (line in Coconut source)
            return _coconut_case_size_1  #140 (line in Coconut source)


        raise _coconut.NotImplementedError  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_match_params('1 d', {"d": 'Delta', "return": 'int'})  #134 (line in Coconut source)
    def columnByte(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """
    columnByte :: Delta -> Int64
    """  #134 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        if not _coconut_match_check_4:  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_4 = True  #139 (line in Coconut source)
            if _coconut_match_check_4:  #139 (line in Coconut source)
                _coconut_match_check_4 = False  #139 (line in Coconut source)
                if not _coconut_match_check_4:  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_49, Columns):  #139 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Columns and _coconut.len(_coconut_match_temp_49) == 2 else _coconut_match_data_fields(_coconut_match_temp_49, Columns, 'Columns', 2)  #139 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #139 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_50[1]  #139 (line in Coconut source)
                            _coconut_match_check_4 = True  #139 (line in Coconut source)
                    if _coconut_match_check_4:  #139 (line in Coconut source)
                        size = _coconut_match_set_name_size  #139 (line in Coconut source)

                if not _coconut_match_check_4:  #139 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_49  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, Tab):  #139 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Tab and _coconut.len(_coconut_match_temp_51) == 3 else _coconut_match_data_fields(_coconut_match_temp_51, Tab, 'Tab', 3)  #139 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #139 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_52[2]  #139 (line in Coconut source)
                            _coconut_match_check_4 = True  #139 (line in Coconut source)
                    if _coconut_match_check_4:  #139 (line in Coconut source)
                        size = _coconut_match_set_name_size  #139 (line in Coconut source)

            if _coconut_match_check_4:  #139 (line in Coconut source)

                return size  #139 (line in Coconut source)

        if not _coconut_match_check_4:  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_4 = True  #140 (line in Coconut source)
            if _coconut_match_check_4:  #140 (line in Coconut source)
                _coconut_match_check_4 = False  #140 (line in Coconut source)
                if not _coconut_match_check_4:  #140 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, Lines):  #140 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Lines and _coconut.len(_coconut_match_temp_53) == 4 else _coconut_match_data_fields(_coconut_match_temp_53, Lines, 'Lines', 4)  #140 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #140 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_54[3]  #140 (line in Coconut source)
                            _coconut_match_check_4 = True  #140 (line in Coconut source)
                    if _coconut_match_check_4:  #140 (line in Coconut source)
                        size = _coconut_match_set_name_size  #140 (line in Coconut source)

                if not _coconut_match_check_4:  #140 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_53  #140 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_55, Directed):  #140 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is Directed and _coconut.len(_coconut_match_temp_55) == 5 else _coconut_match_data_fields(_coconut_match_temp_55, Directed, 'Directed', 5)  #140 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #140 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_56[4]  #140 (line in Coconut source)
                            _coconut_match_check_4 = True  #140 (line in Coconut source)
                    if _coconut_match_check_4:  #140 (line in Coconut source)
                        size = _coconut_match_set_name_size  #140 (line in Coconut source)

            if _coconut_match_check_4:  #140 (line in Coconut source)

                return size  #140 (line in Coconut source)



        if _coconut_match_check_4 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def columnByte', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




def nextTab(x: int) -> int:  #143 (line in Coconut source)
    """
    nextTab :: Int64 -> Int64
    """  #146 (line in Coconut source)
    return x + (8 - x % 8)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextTab)  #143 (line in Coconut source)


if TYPE_CHECKING:  #150 (line in Coconut source)
    def rewind(d: Delta) -> Delta:  #150 (line in Coconut source)
        """
    rewind :: Delta -> Delta
    -- the start of the line
    """  #150 (line in Coconut source)

        if _coconut.isinstance(d, Lines):  #156 (line in Coconut source)
            _coconut_case_n_3 = d.lines  #156 (line in Coconut source)
            _coconut_case_size_2 = d.size  #156 (line in Coconut source)
            _coconut_case_line_0 = d.lineSize  #156 (line in Coconut source)
            return Lines(_coconut_case_n_3, 0, _coconut_case_size_2 - _coconut_case_line_0, 0)  #156 (line in Coconut source)
        if _coconut.isinstance(d, Directed):  #157 (line in Coconut source)
            file = d.file  #157 (line in Coconut source)
            _coconut_case_n_4 = d.lines  #157 (line in Coconut source)
            _coconut_case_size_3 = d.size  #157 (line in Coconut source)
            _coconut_case_line_1 = d.lineSize  #157 (line in Coconut source)
            return Directed(file, _coconut_case_n_4, 0, _coconut_case_size_3 - _coconut_case_line_1, 0)  #157 (line in Coconut source)
        return Columns(0, 0)  #158 (line in Coconut source)


else:  #150 (line in Coconut source)
    @_coconut_match_params('1 d', {"d": 'Delta', "return": 'Delta'})  #150 (line in Coconut source)
    def rewind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
        """
    rewind :: Delta -> Delta
    -- the start of the line
    """  #150 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #150 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #150 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
        if not _coconut_match_check_5:  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Lines):  #156 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Lines and _coconut.len(_coconut_match_temp_57) == 4 else _coconut_match_data_fields(_coconut_match_temp_57, Lines, 'Lines', 4)  #156 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_58[0]  #156 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_58[2]  #156 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_58[3]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_5 = True  #156 (line in Coconut source)
            if _coconut_match_check_5:  #156 (line in Coconut source)
                n = _coconut_match_set_name_n  #156 (line in Coconut source)
                size = _coconut_match_set_name_size  #156 (line in Coconut source)
                line = _coconut_match_set_name_line  #156 (line in Coconut source)

                return Lines(n, 0, size - line, 0)  #156 (line in Coconut source)

        if not _coconut_match_check_5:  #157 (line in Coconut source)
            if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, Directed):  #157 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is Directed and _coconut.len(_coconut_match_temp_59) == 5 else _coconut_match_data_fields(_coconut_match_temp_59, Directed, 'Directed', 5)  #157 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_file = _coconut_match_temp_60[0]  #157 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_60[1]  #157 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_60[3]  #157 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_60[4]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_5 = True  #157 (line in Coconut source)
            if _coconut_match_check_5:  #157 (line in Coconut source)
                file = _coconut_match_set_name_file  #157 (line in Coconut source)
                n = _coconut_match_set_name_n  #157 (line in Coconut source)
                size = _coconut_match_set_name_size  #157 (line in Coconut source)
                line = _coconut_match_set_name_line  #157 (line in Coconut source)

                return Directed(file, n, 0, size - line, 0)  #157 (line in Coconut source)

        if not _coconut_match_check_5:  #158 (line in Coconut source)
            if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_5 = True  #158 (line in Coconut source)
            if _coconut_match_check_5:  #158 (line in Coconut source)

                return Columns(0, 0)  #158 (line in Coconut source)



        if _coconut_match_check_5 is False:  #150 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rewind', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)




def near(x: T.Any, y: T.Any) -> bool:  #161 (line in Coconut source)
    """
    near :: (HasDelta s, HasDelta t) => s -> t -> Bool
    -- whether both are in the same line
    """  #165 (line in Coconut source)
    return rewind(delta(x)) == rewind(delta(y))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(near)  #161 (line in Coconut source)


__all__ = [  #169 (line in Coconut source)
    "bytes_",  #170 (line in Coconut source)
    "column",  #171 (line in Coconut source)
    "columnByte",  #172 (line in Coconut source)
    "Columns",  #173 (line in Coconut source)
    "delta",  #174 (line in Coconut source)
    "Delta",  #175 (line in Coconut source)
    "Directed",  #176 (line in Coconut source)
    "Lines",  #177 (line in Coconut source)
    "near",  #178 (line in Coconut source)
    "nextTab",  #179 (line in Coconut source)
    "prettyDelta",  #180 (line in Coconut source)
    "rewind",  #181 (line in Coconut source)
    "Tab"]  #182 (line in Coconut source)

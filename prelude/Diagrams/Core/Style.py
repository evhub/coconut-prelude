#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x320affa6

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Diagrams/Core/Style.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Core.Style (the diagrams-core package): what things look like, as a
collection of attributes, which has at most one of each type.

    data Wobbly(howMuch: float):
        def __mappend__(self, other) = other

    applyAttr(Wobbly(2), circle(1))

An attribute's type should be a Semigroup, whose x <> y joins one that's been
applied to a whole diagram, x, with one from inside of it, y.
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import _is_plain_tuple  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import rebuild  #16 (line in Coconut source)
from prelude.base.instances import defines  #17 (line in Coconut source)
from prelude.base.instances import method  #17 (line in Coconut source)
from prelude.base.instances import noInstance  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #19 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #20 (line in Coconut source)
from prelude.Diagrams.Core.Measure import Measured  #21 (line in Coconut source)
from prelude.Diagrams.Core.Measure import fromMeasured  #21 (line in Coconut source)
from prelude.Diagrams.Core.Measure import scaleLocal  #21 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #22 (line in Coconut source)
from prelude.Diagrams.Core.Transform import avgScale  #22 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #22 (line in Coconut source)


class _coconut_union_Attribute_(_coconut.union_base):  #25 (line in Coconut source)
    """
    data Attribute v n
    -- a value that stays the same, one that depends on how large the diagram
    --  is (with its type), or one that's transformed along with the diagram
    """  #30 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Attribute], _coconut.typing.Type[MAttribute], _coconut.typing.Type[TAttribute]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Attribute_]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('Attribute', 'MAttribute', 'TAttribute')  #25 (line in Coconut source)

    if TYPE_CHECKING:  #35 (line in Coconut source)
        def __mappend__(self: Attribute_, other: Attribute_) -> Attribute_:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)

            if _coconut.isinstance(self, Attribute) and _coconut.isinstance(other, Attribute):  #37 (line in Coconut source)
                _coconut_case_x_0 = self.value  #37 (line in Coconut source)
                _coconut_case_y_0 = other.value  #37 (line in Coconut source)
                return Attribute(mappend(_coconut_case_x_0, _coconut_case_y_0))  #37 (line in Coconut source)
            if _coconut.isinstance(self, MAttribute) and _coconut.isinstance(other, MAttribute):  #38 (line in Coconut source)
                kind = self.kind  #38 (line in Coconut source)
                _coconut_case_x_1 = self.value  #38 (line in Coconut source)
                _coconut_case_y_1 = other.value  #38 (line in Coconut source)
                return MAttribute(kind, mappend(_coconut_case_x_1, _coconut_case_y_1))  #38 (line in Coconut source)
            if _coconut.isinstance(self, TAttribute) and _coconut.isinstance(other, TAttribute):  #39 (line in Coconut source)
                _coconut_case_x_2 = self.value  #39 (line in Coconut source)
                _coconut_case_y_2 = other.value  #39 (line in Coconut source)
                return TAttribute(mappend(_coconut_case_x_2, _coconut_case_y_2))  #39 (line in Coconut source)
            return other  #40 (line in Coconut source)

    else:  #35 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Attribute_', "return": 'Attribute_'}, classdict=_coconut.locals())  #35 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #35 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #35 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
            if not _coconut_match_check_0:  #37 (line in Coconut source)
                if _coconut_match_args_len == 2:  #37 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #37 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_0, Attribute)) and (_coconut.isinstance(_coconut_match_temp_1, Attribute)):  #37 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Attribute and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Attribute, 'Attribute', 1)  #37 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Attribute and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, Attribute, 'Attribute', 1)  #37 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #37 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #37 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_3[0]  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    x = _coconut_match_set_name_x  #37 (line in Coconut source)
                    y = _coconut_match_set_name_y  #37 (line in Coconut source)

                    return Attribute(mappend(x, y))  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                if _coconut_match_args_len == 2:  #38 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #38 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #38 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_4, MAttribute)) and (_coconut.isinstance(_coconut_match_temp_5, MAttribute)):  #38 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is MAttribute and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, MAttribute, 'MAttribute', 2)  #38 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is MAttribute and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, MAttribute, 'MAttribute', 2)  #38 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #38 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_6[0]  #38 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6[1]  #38 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_7[1]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #38 (line in Coconut source)
                    x = _coconut_match_set_name_x  #38 (line in Coconut source)
                    y = _coconut_match_set_name_y  #38 (line in Coconut source)

                    return MAttribute(kind, mappend(x, y))  #38 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                if _coconut_match_args_len == 2:  #39 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #39 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_8, TAttribute)) and (_coconut.isinstance(_coconut_match_temp_9, TAttribute)):  #39 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TAttribute and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, TAttribute, 'TAttribute', 1)  #39 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is TAttribute and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, TAttribute, 'TAttribute', 1)  #39 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #39 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[0]  #39 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_11[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    x = _coconut_match_set_name_x  #39 (line in Coconut source)
                    y = _coconut_match_set_name_y  #39 (line in Coconut source)

                    return TAttribute(mappend(x, y))  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #40 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_12  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    other = _coconut_match_set_name_other  #40 (line in Coconut source)

                    return other  #40 (line in Coconut source)


            if _coconut_match_check_0 is False:  #35 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)




    if TYPE_CHECKING:  #42 (line in Coconut source)
        def __transform__(self: Attribute_, t: Transformation) -> Attribute_:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #42 (line in Coconut source)
                if _coconut.isinstance(self, Attribute) or _coconut.isinstance(self, MAttribute) or _coconut.isinstance(self, TAttribute):  #42 (line in Coconut source)
                    pass  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #42 (line in Coconut source)
            if _coconut.isinstance(self, Attribute):  #44 (line in Coconut source)
                _coconut_case_self_0 = self  #44 (line in Coconut source)
                return _coconut_case_self_0  #44 (line in Coconut source)
            if _coconut.isinstance(self, MAttribute):  #45 (line in Coconut source)
                kind = self.kind  #45 (line in Coconut source)
                _coconut_case_x_3 = self.value  #45 (line in Coconut source)
                return MAttribute(kind, scaleLocal(avgScale(t), _coconut_case_x_3))  #45 (line in Coconut source)
            if _coconut.isinstance(self, TAttribute):  #46 (line in Coconut source)
                _coconut_case_x_4 = self.value  #46 (line in Coconut source)
                return TAttribute(transform(t, _coconut_case_x_4))  #46 (line in Coconut source)


            raise _coconut.NotImplementedError  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        @_coconut_match_params('0 self, t', {"t": 'Transformation', "return": 'Attribute_'}, classdict=_coconut.locals())  #42 (line in Coconut source)
        def __transform__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
            if not _coconut_match_check_1:  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #44 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #44 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Attribute):  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_1 = True  #44 (line in Coconut source)
                if _coconut_match_check_1:  #44 (line in Coconut source)
                    self = _coconut_match_set_name_self  #44 (line in Coconut source)

                    return self  #44 (line in Coconut source)

            if not _coconut_match_check_1:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #45 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, MAttribute):  #45 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is MAttribute and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, MAttribute, 'MAttribute', 2)  #45 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_15  #45 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_kind = _coconut_match_temp_16[0]  #45 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_16[1]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_1 = True  #45 (line in Coconut source)
                if _coconut_match_check_1:  #45 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #45 (line in Coconut source)
                    x = _coconut_match_set_name_x  #45 (line in Coconut source)
                    t = _coconut_match_set_name_t  #45 (line in Coconut source)

                    return MAttribute(kind, scaleLocal(avgScale(t), x))  #45 (line in Coconut source)

            if not _coconut_match_check_1:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #46 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, TAttribute):  #46 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is TAttribute and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, TAttribute, 'TAttribute', 1)  #46 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_18  #46 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #46 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_19[0]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_1 = True  #46 (line in Coconut source)
                if _coconut_match_check_1:  #46 (line in Coconut source)
                    x = _coconut_match_set_name_x  #46 (line in Coconut source)
                    t = _coconut_match_set_name_t  #46 (line in Coconut source)

                    return TAttribute(transform(t, x))  #46 (line in Coconut source)



            if _coconut_match_check_1 is False:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __transform__', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Attribute_ = _coconut.class_named(_coconut_py_str('Attribute_'))(_coconut_union_Attribute_)  #25 (line in Coconut source)
class Attribute(_coconut_union_Attribute_, _coconut.NamedTuple("Attribute", [("value", 'T.Any')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('value',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        value: T.Any  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #31 (line in Coconut source)
class MAttribute(_coconut_union_Attribute_, _coconut.NamedTuple("MAttribute", [("kind", 'type'), ("value", 'Measured[T.Any]')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('kind', 'value')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        kind: type  #32 (line in Coconut source)
        value: Measured[T.Any]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, value,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'value'))  #32 (line in Coconut source)
class TAttribute(_coconut_union_Attribute_, _coconut.NamedTuple("TAttribute", [("value", 'T.Any')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('value',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        value: T.Any  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #33 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    Attribute_: _coconut.typing.TypeAlias = Attribute | MAttribute | TAttribute  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_Attribute_.__union_variants__ = (Attribute, MAttribute, TAttribute)  #25 (line in Coconut source)
    _coconut_union_Attribute_.__union__ = _coconut_union_Attribute_  #25 (line in Coconut source)
    Attribute_ = _coconut_union_Attribute_  #25 (line in Coconut source)

if TYPE_CHECKING:  #49 (line in Coconut source)
    def attributeType(attribute: Attribute_) -> type:  #49 (line in Coconut source)
        """
    attributeType :: Attribute v n -> TypeRep
    """  #49 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #49 (line in Coconut source)
            if _coconut.isinstance(attribute, Attribute) or _coconut.isinstance(attribute, MAttribute) or _coconut.isinstance(attribute, TAttribute):  #49 (line in Coconut source)
                pass  #49 (line in Coconut source)
            else:  #49 (line in Coconut source)
                _coconut.match_must_be_total(attribute)  #49 (line in Coconut source)
        if _coconut.isinstance(attribute, Attribute):  #54 (line in Coconut source)
            _coconut_case_x_5 = attribute.value  #54 (line in Coconut source)
            return _coconut_case_x_5.__class__  #54 (line in Coconut source)
        if _coconut.isinstance(attribute, MAttribute):  #55 (line in Coconut source)
            kind = attribute.kind  #55 (line in Coconut source)
            return kind  #55 (line in Coconut source)
        if _coconut.isinstance(attribute, TAttribute):  #56 (line in Coconut source)
            _coconut_case_x_6 = attribute.value  #56 (line in Coconut source)
            return _coconut_case_x_6.__class__  #56 (line in Coconut source)


        raise _coconut.NotImplementedError  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    @_coconut_match_params('1 attribute', {"attribute": 'Attribute_', "return": 'type'})  #49 (line in Coconut source)
    def attributeType(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        """
    attributeType :: Attribute v n -> TypeRep
    """  #49 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        if not _coconut_match_check_2:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Attribute):  #54 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Attribute and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, Attribute, 'Attribute', 1)  #54 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_2 = True  #54 (line in Coconut source)
            if _coconut_match_check_2:  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)

                return x.__class__  #54 (line in Coconut source)

        if not _coconut_match_check_2:  #55 (line in Coconut source)
            if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, MAttribute):  #55 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is MAttribute and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, MAttribute, 'MAttribute', 2)  #55 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #55 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_23[0]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_2 = True  #55 (line in Coconut source)
            if _coconut_match_check_2:  #55 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #55 (line in Coconut source)

                return kind  #55 (line in Coconut source)

        if not _coconut_match_check_2:  #56 (line in Coconut source)
            if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, TAttribute):  #56 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is TAttribute and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, TAttribute, 'TAttribute', 1)  #56 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #56 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25[0]  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_2 = True  #56 (line in Coconut source)
            if _coconut_match_check_2:  #56 (line in Coconut source)
                x = _coconut_match_set_name_x  #56 (line in Coconut source)

                return x.__class__  #56 (line in Coconut source)



        if _coconut_match_check_2 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def attributeType', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




if TYPE_CHECKING:  #59 (line in Coconut source)
    def unmeasureAttribute(globalUnit: float, normalUnit: float, attribute: Attribute_) -> Attribute_:  #59 (line in Coconut source)
        """
    unmeasureAttribute :: Num n => n -> n -> Attribute v n -> Attribute v n
    -- from the sizes of a global and a normalized unit
    """  #59 (line in Coconut source)

        if _coconut.isinstance(attribute, MAttribute):  #65 (line in Coconut source)
            x = attribute.value  #65 (line in Coconut source)
            g = globalUnit  #65 (line in Coconut source)
            n = normalUnit  #65 (line in Coconut source)
            return Attribute(fromMeasured(g, n, x))  #65 (line in Coconut source)
        return attribute  #66 (line in Coconut source)


else:  #59 (line in Coconut source)
    @_coconut_match_params('2 globalUnit, normalUnit, attribute', {"globalUnit": 'float', "normalUnit": 'float', "attribute": 'Attribute_', "return": 'Attribute_'})  #59 (line in Coconut source)
    def unmeasureAttribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)
        """
    unmeasureAttribute :: Num n => n -> n -> Attribute v n -> Attribute v n
    -- from the sizes of a global and a normalized unit
    """  #59 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #59 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
        if not _coconut_match_check_3:  #65 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("g" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #65 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #65 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[1]  #65 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, MAttribute):  #65 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is MAttribute and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, MAttribute, 'MAttribute', 2)  #65 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #65 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[1]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_3 = True  #65 (line in Coconut source)
            if _coconut_match_check_3:  #65 (line in Coconut source)
                g = _coconut_match_set_name_g  #65 (line in Coconut source)
                n = _coconut_match_set_name_n  #65 (line in Coconut source)
                x = _coconut_match_set_name_x  #65 (line in Coconut source)

                return Attribute(fromMeasured(g, n, x))  #65 (line in Coconut source)

        if not _coconut_match_check_3:  #66 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("attribute" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("attribute")  #66 (line in Coconut source)
                _coconut_match_set_name_attribute = _coconut_match_temp_28  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_3 = True  #66 (line in Coconut source)
            if _coconut_match_check_3:  #66 (line in Coconut source)
                attribute = _coconut_match_set_name_attribute  #66 (line in Coconut source)

                return attribute  #66 (line in Coconut source)



        if _coconut_match_check_3 is False:  #59 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unmeasureAttribute', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)




if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def unwrapAttribute(attribute: Attribute_) -> Maybe[T.Any]:  #69 (line in Coconut source)
        """
    unwrapAttribute :: AttributeClass a => Attribute v n -> Maybe a
    -- unless it's still measured
    """  #69 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #69 (line in Coconut source)
            if _coconut.isinstance(attribute, Attribute) or _coconut.isinstance(attribute, MAttribute) or _coconut.isinstance(attribute, TAttribute):  #69 (line in Coconut source)
                pass  #69 (line in Coconut source)
            else:  #69 (line in Coconut source)
                _coconut.match_must_be_total(attribute)  #69 (line in Coconut source)
        if _coconut.isinstance(attribute, Attribute):  #75 (line in Coconut source)
            _coconut_case_x_7 = attribute.value  #75 (line in Coconut source)
            return Just(_coconut_case_x_7)  #75 (line in Coconut source)
        if _coconut.isinstance(attribute, MAttribute):  #76 (line in Coconut source)
            return nothing  #76 (line in Coconut source)
        if _coconut.isinstance(attribute, TAttribute):  #77 (line in Coconut source)
            _coconut_case_x_8 = attribute.value  #77 (line in Coconut source)
            return Just(_coconut_case_x_8)  #77 (line in Coconut source)


        raise _coconut.NotImplementedError  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('1 attribute', {"attribute": 'Attribute_', "return": 'Maybe[T.Any]'})  #69 (line in Coconut source)
    def unwrapAttribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """
    unwrapAttribute :: AttributeClass a => Attribute v n -> Maybe a
    -- unless it's still measured
    """  #69 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        if not _coconut_match_check_4:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Attribute):  #75 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Attribute and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, Attribute, 'Attribute', 1)  #75 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_30[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_4 = True  #75 (line in Coconut source)
            if _coconut_match_check_4:  #75 (line in Coconut source)
                x = _coconut_match_set_name_x  #75 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #75 (line in Coconut source)

        if not _coconut_match_check_4:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, MAttribute):  #76 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is MAttribute and _coconut.len(_coconut_match_temp_31) == 2 else _coconut_match_data_fields(_coconut_match_temp_31, MAttribute, 'MAttribute', 2)  #76 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_4 = True  #76 (line in Coconut source)
            if _coconut_match_check_4:  #76 (line in Coconut source)

                return nothing  #76 (line in Coconut source)

        if not _coconut_match_check_4:  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, TAttribute):  #77 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is TAttribute and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, TAttribute, 'TAttribute', 1)  #77 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_4 = True  #77 (line in Coconut source)
            if _coconut_match_check_4:  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #77 (line in Coconut source)



        if _coconut_match_check_4 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unwrapAttribute', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




class Style(_coconut.NamedTuple("Style", [("attributes", 'T.Mapping[type, Attribute_]')])):  #80 (line in Coconut source)
    """
    newtype Style v n
    """  #83 (line in Coconut source)

    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('attributes',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        attributes: T.Mapping[type, Attribute_]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attributes,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    def __new__(cls, attributes: T.Mapping[type, Attribute_]=frozendict()):  #80 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (attributes,))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #80 (line in Coconut source)
        _field_defaults = {"attributes": __new__.__defaults__[0]}  #80 (line in Coconut source)

    if TYPE_CHECKING:  #85 (line in Coconut source)
        def __mappend__(self, other: Style) -> Style:  #85 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #85 (line in Coconut source)
                if _coconut.isinstance(self, _coconut.unhandled_data_type(Style, 1)[0] or Style):  #85 (line in Coconut source)
                    if _coconut.isinstance(other, _coconut.unhandled_data_type(Style, 1)[0] or Style):  #85 (line in Coconut source)
                        pass  #85 (line in Coconut source)
                    else:  #85 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #85 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #85 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Style, 'Style', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Style, 'Style', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Style, 'Style', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
            if _coconut.isinstance(other, Style):  #87 (line in Coconut source)
                _coconut_case_ys_0 = _coconut.data_fields_tuple(_coconut.fields_of(Style)(other))[0]  #87 (line in Coconut source)
                if not _coconut_case_ys_0:  #87 (line in Coconut source)
                    return self  #87 (line in Coconut source)
            if _coconut.isinstance(self, Style):  #88 (line in Coconut source)
                _coconut_case_xs_0 = _coconut.data_fields_tuple(_coconut.fields_of(Style)(self))[0]  #88 (line in Coconut source)
                if not _coconut_case_xs_0:  #88 (line in Coconut source)
                    return other  #88 (line in Coconut source)
            if _coconut.isinstance(self, Style) and _coconut.isinstance(other, Style):  #89 (line in Coconut source)
                _coconut_case_xs_1 = _coconut_case_ys_1 = _coconut_sentinel  #89 (line in Coconut source)
                return Style(frozendict({  #89 (line in Coconut source)
                    **_coconut_case_xs_1, **{k: _coconut_case_xs_1[k].__mappend__(y) if k in _coconut_case_xs_1 else y for k, y in _coconut_case_ys_1.items()}}))  #90 (line in Coconut source)

            raise _coconut.NotImplementedError  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'Style', "return": 'Style'}, classdict=_coconut.locals())  #85 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #85 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #85 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #85 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
            if not TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_temp_36 = _coconut_sentinel  #85 (line in Coconut source)
            if not _coconut_match_check_5:  #87 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1]  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, Style):  #87 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_37, Style, 'Style', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #87 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_36[0]  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_5 = True  #87 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #87 (line in Coconut source)
                            _coconut_match_check_5 = None  #87 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_37, Style, 'Style', 1, ())  #87 (line in Coconut source)
                if _coconut_match_check_5:  #87 (line in Coconut source)
                    self = _coconut_match_set_name_self  #87 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #87 (line in Coconut source)
                    if not ys:  #87 (line in Coconut source)

                        return self  #87 (line in Coconut source)
                    else:  #87 (line in Coconut source)
                        _coconut_match_check_5 = False  #87 (line in Coconut source)

            if not _coconut_match_check_5:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #88 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #88 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, Style):  #88 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_38, Style, 'Style', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_39  #88 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #88 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_35[0]  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_5 = True  #88 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #88 (line in Coconut source)
                            _coconut_match_check_5 = None  #88 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_38, Style, 'Style', 1, ())  #88 (line in Coconut source)
                if _coconut_match_check_5:  #88 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #88 (line in Coconut source)
                    other = _coconut_match_set_name_other  #88 (line in Coconut source)
                    if not xs:  #88 (line in Coconut source)

                        return other  #88 (line in Coconut source)
                    else:  #88 (line in Coconut source)
                        _coconut_match_check_5 = False  #88 (line in Coconut source)

            if not _coconut_match_check_5:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
                if _coconut_match_args_len == 2:  #89 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[0]  #89 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1]  #89 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_35 is _coconut_match_temp_40 or _coconut.isinstance(_coconut_match_temp_40, Style))) and ((not TYPE_CHECKING and _coconut_match_temp_36 is _coconut_match_temp_41 or _coconut.isinstance(_coconut_match_temp_41, Style))):  #89 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Style, 'Style', 1) if TYPE_CHECKING or _coconut_match_temp_35 is not _coconut_match_temp_40 else _coconut_match_temp_40  # type: _coconut_matched_fields  #89 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, Style, 'Style', 1) if TYPE_CHECKING or _coconut_match_temp_36 is not _coconut_match_temp_41 else _coconut_match_temp_41  # type: _coconut_matched_fields  #89 (line in Coconut source)
                        if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_43 is not None):  #89 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_42[0]  #89 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_43[0]  #89 (line in Coconut source)
                            if not _coconut_match_kwargs:  #89 (line in Coconut source)
                                _coconut_match_check_5 = True  #89 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #89 (line in Coconut source)
                            _coconut_match_check_5 = None  #89 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_40, Style, 'Style', 1, ())  #89 (line in Coconut source)
                if _coconut_match_check_5:  #89 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #89 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #89 (line in Coconut source)

                    return Style(frozendict({  #89 (line in Coconut source)
                        **xs, **{k: xs[k].__mappend__(y) if k in xs else y for k, y in ys.items()}}))  #90 (line in Coconut source)


            if not _coconut_match_check_5:  #85 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_0)  #85 (line in Coconut source)




    @staticmethod  #93 (line in Coconut source)
    def __mempty__() -> Style:  #94 (line in Coconut source)
        return Style()  #94 (line in Coconut source)


    def __transform__(self, t: Transformation) -> Style:  #96 (line in Coconut source)
        return (Style(  #97 (line in Coconut source)
                frozendict({k: x.__transform__(t) for k, x in self.attributes.items()}))  #98 (line in Coconut source)
            if self.attributes  #100 (line in Coconut source)
            else self)  #101 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __applyStyle__(self, style: Style) -> Style:  #104 (line in Coconut source)
        return _coconut_tail_call_of(style.__mappend__)(self)  #104 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attributes',))  #104 (line in Coconut source)

def attributeToStyle(attribute: Attribute_) -> Style:  #107 (line in Coconut source)
    """
    attributeToStyle :: Attribute v n -> Style v n
    """  #110 (line in Coconut source)
    return Style(frozendict({attributeType(attribute): attribute}))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeToStyle)  #107 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def getAttr(kind: type[_coconut_typevar_A_0], style: Style) -> Maybe[_coconut_typevar_A_0]:  #114 (line in Coconut source)
    """
    getAttr :: AttributeClass a => Style v n -> Maybe a
    -- the attribute with that type, which is passed first
    """  #118 (line in Coconut source)
    if kind in style.attributes:  #119 (line in Coconut source)
        return _coconut_tail_call_of(unwrapAttribute)(style.attributes[kind])  #119 (line in Coconut source)
    return nothing  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAttr)  #114 (line in Coconut source)


def unmeasureAttrs(globalUnit: float, normalUnit: float, style: Style) -> Style:  #122 (line in Coconut source)
    """
    unmeasureAttrs :: Num n => n -> n -> Style v n -> Style v n
    """  #125 (line in Coconut source)
    return Style(  #126 (line in Coconut source)
        frozendict({  #127 (line in Coconut source)
                k: unmeasureAttribute(globalUnit, normalUnit, x)  #129 (line in Coconut source)
                for k, x in style.attributes.items()}))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unmeasureAttrs)  #122 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _at(  #136 (line in Coconut source)
    kind: type,  #137 (line in Coconut source)
    unwrapped: _coconut.typing.Callable[[Attribute_], Maybe[T.Any]],  #138 (line in Coconut source)
    wrapped: _coconut.typing.Callable[[T.Any], Attribute_]  #139 (line in Coconut source)
    ) -> Lens:  #140 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        def put(style: Style, x: Maybe[T.Any]) -> Style:  #141 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #141 (line in Coconut source)
                if _coconut.isinstance(style, Style):  #141 (line in Coconut source)
                    if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #141 (line in Coconut source)
                        pass  #141 (line in Coconut source)
                    else:  #141 (line in Coconut source)
                        _coconut.match_must_be_total(x)  #141 (line in Coconut source)
                else:  #141 (line in Coconut source)
                    _coconut.match_must_be_total(style)  #141 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #143 (line in Coconut source)
            _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
            _coconut_case_item_0 = x  #143 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #143 (line in Coconut source)
            if _coconut.isinstance(style, Style) and _coconut.bool():  #143 (line in Coconut source)
                assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #143 (line in Coconut source)
                _coconut_case_attributes_0 = style.attributes  #143 (line in Coconut source)
                return Style(  #143 (line in Coconut source)
                    frozendict({k: a for k, a in _coconut_case_attributes_0.items() if k is not kind}))  #144 (line in Coconut source)
            _coconut_case_item_1 = x  #146 (line in Coconut source)
            if _coconut.isinstance(style, Style) and _coconut.bool():  #146 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Just)  #146 (line in Coconut source)
                _coconut_case_attributes_1 = style.attributes  #146 (line in Coconut source)
                _coconut_case_x_9 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #146 (line in Coconut source)
                return Style(  #146 (line in Coconut source)
                    frozendict({**_coconut_case_attributes_1, kind: wrapped(_coconut_case_x_9)}))  #147 (line in Coconut source)

            raise _coconut.NotImplementedError  #141 (line in Coconut source)
    else:  #141 (line in Coconut source)
        @_coconut_match_params('2 style, x', {"style": 'Style', "x": 'Maybe[T.Any]', "return": 'Style'}, closure={"Style": lambda: Style, "Maybe": lambda: Maybe, "T": lambda: T})  #141 (line in Coconut source)
        def put(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #141 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
            if not _coconut_match_check_6:  #143 (line in Coconut source)
                if not TYPE_CHECKING:  #143 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Style)) if _coconut_match_args_len == 2 else False  #143 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #143 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #143 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_args[0]  #143 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_args[1]  #143 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_44, Style))) and (_coconut.isinstance(_coconut_match_temp_45, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #143 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Style and _coconut.len(_coconut_match_temp_44) == 1 else _coconut_match_data_fields(_coconut_match_temp_44, Style, 'Style', 1)  #143 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                            if (_coconut_match_temp_46 is not None) and (_coconut_match_temp_47 is not None):  #143 (line in Coconut source)
                                _coconut_match_set_name_attributes = _coconut_match_temp_46[0]  #143 (line in Coconut source)
                                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                                    _coconut_match_check_6 = True  #143 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #143 (line in Coconut source)
                                _coconut_match_check_6 = None  #143 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_45, Nothing, 'Nothing', 0, ())  #143 (line in Coconut source)
                    if _coconut_match_check_6:  #143 (line in Coconut source)
                        attributes = _coconut_match_set_name_attributes  #143 (line in Coconut source)

                        return Style(  #143 (line in Coconut source)
                            frozendict({k: a for k, a in attributes.items() if k is not kind}))  #144 (line in Coconut source)

            if not _coconut_match_check_6:  #146 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #146 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #146 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_args[0]  #146 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[1]  #146 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_48, Style))) and (_coconut.isinstance(_coconut_match_temp_49, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #146 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Style and _coconut.len(_coconut_match_temp_48) == 1 else _coconut_match_data_fields(_coconut_match_temp_48, Style, 'Style', 1)  #146 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_49, Just, 'Just', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                            if (_coconut_match_temp_50 is not None) and (_coconut_match_temp_51 is not None):  #146 (line in Coconut source)
                                _coconut_match_set_name_attributes = _coconut_match_temp_50[0]  #146 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_51[0]  #146 (line in Coconut source)
                                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                                    _coconut_match_check_6 = True  #146 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #146 (line in Coconut source)
                                _coconut_match_check_6 = None  #146 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_49, Just, 'Just', 1, ())  #146 (line in Coconut source)
                    if _coconut_match_check_6:  #146 (line in Coconut source)
                        attributes = _coconut_match_set_name_attributes  #146 (line in Coconut source)
                        x = _coconut_match_set_name_x  #146 (line in Coconut source)

                        return Style(  #146 (line in Coconut source)
                            frozendict({**attributes, kind: wrapped(x)}))  #147 (line in Coconut source)


            if not _coconut_match_check_6:  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def put', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_1)  #141 (line in Coconut source)




    return _coconut_tail_call_of(lens)(  #150 (line in Coconut source)
        lambda style: unwrapped(  #151 (line in Coconut source)
            style.attributes[kind]  #152 (line in Coconut source)
        ) if kind in style.attributes else nothing,  #153 (line in Coconut source)
        put)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #136 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def atAttr(kind: type) -> Lens:  #158 (line in Coconut source)
    """
    atAttr :: AttributeClass a => Lens' (Style v n) (Maybe a)
    -- to the attribute with that type
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_at)(kind, unwrapAttribute, Attribute)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atAttr)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def atMAttr(kind: type) -> Lens:  #166 (line in Coconut source)
    """
    atMAttr :: (AttributeClass a, Typeable n) => Lens' (Style v n) (Maybe (Measured n a))
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_at)(  #170 (line in Coconut source)
        kind,  #171 (line in Coconut source)
        lambda x: Just(x.value) if (_coconut.isinstance)(x, MAttribute) else nothing,  #172 (line in Coconut source)
        _coconut_partial(MAttribute, kind))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atMAttr)  #166 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def atTAttr(kind: type) -> Lens:  #177 (line in Coconut source)
    """
    atTAttr :: (AttributeClass a, Transformable a) => Lens' (Style v n) (Maybe a)
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(_at)(kind, unwrapAttribute, TAttribute)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atTAttr)  #177 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def applyStyle(style: Style, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #184 (line in Coconut source)
        """
    applyStyle :: HasStyle a => Style (V a) (N a) -> a -> a
    -- which only changes attributes that aren't already set. A type of your
    --  own that has a style defines __applyStyle__.
    """  #184 (line in Coconut source)

        if _coconut.bool():  #191 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #191 (line in Coconut source)
            return method(_coconut_case_x_10, "__applyStyle__")(style)  #191 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Measured, _coconut.typing.cast(Measured, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #192 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #192 (line in Coconut source)
            m = _coconut_sentinel  #192 (line in Coconut source)
            return T.cast(T.Any, m.__fmap__(_coconut_partial(applyStyle, style)))  #192 (line in Coconut source)
        if _coconut.bool():  #193 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_sentinel  #193 (line in Coconut source)
            return rebuild(  #193 (line in Coconut source)
                _coconut_case_xs_2, (applyStyle(style, x) for x in _coconut_case_xs_2))  #194 (line in Coconut source)
        if _coconut.bool():  #196 (line in Coconut source)
            _coconut_case_xs_3 = _coconut_sentinel  #196 (line in Coconut source)
            return T.cast(  #196 (line in Coconut source)
                T.Any, tuple((applyStyle(style, x) for x in _coconut_case_xs_3)))  #197 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(T.Mapping, _coconut.typing.cast(T.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #199 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #200 (line in Coconut source)
            _coconut_case_xs_4 = _coconut_sentinel  #199 (line in Coconut source)
            return T.cast(  #199 (line in Coconut source)
                T.Any, rebuild(_coconut_case_xs_4, ((k, applyStyle(style, x)) for k, x in _coconut_case_xs_4.items())))  #200 (line in Coconut source)
        func = _coconut_sentinel  #202 (line in Coconut source)
        if callable(func):  #202 (line in Coconut source)
            return T.cast(T.Any, lambda x: applyStyle(style, func(x)))  #202 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #203 (line in Coconut source)
        return noInstance("HasStyle", _coconut_case_x_11)  #203 (line in Coconut source)


else:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    @_coconut_match_params('0 style, x', {"style": 'Style'})  #184 (line in Coconut source)
    def applyStyle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)
        """
    applyStyle :: HasStyle a => Style (V a) (N a) -> a -> a
    -- which only changes attributes that aren't already set. A type of your
    --  own that has a style defines __applyStyle__.
    """  #184 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #184 (line in Coconut source)
        if not _coconut_match_check_7:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #191 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_52  #191 (line in Coconut source)
                if (defines)(_coconut_match_temp_53, "__applyStyle__"):  #191 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_53  #191 (line in Coconut source)
                    if not _coconut_match_kwargs:  #191 (line in Coconut source)
                        _coconut_match_check_7 = True  #191 (line in Coconut source)
            if _coconut_match_check_7:  #191 (line in Coconut source)
                style = _coconut_match_set_name_style  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)

                return _coconut_tail_call_of(method(x, "__applyStyle__"))(style)  #191 (line in Coconut source)

        if not _coconut_match_check_7:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #192 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #192 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_54  #192 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_55, Measured):  #192 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_55  #192 (line in Coconut source)
                    if not _coconut_match_kwargs:  #192 (line in Coconut source)
                        _coconut_match_check_7 = True  #192 (line in Coconut source)
            if _coconut_match_check_7:  #192 (line in Coconut source)
                style = _coconut_match_set_name_style  #192 (line in Coconut source)
                m = _coconut_match_set_name_m  #192 (line in Coconut source)

                return T.cast(T.Any, m.__fmap__(_coconut_partial(applyStyle, style)))  #192 (line in Coconut source)

        if not _coconut_match_check_7:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #193 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #193 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_56  #193 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_57, (list, set, frozenset)):  #193 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_57  #193 (line in Coconut source)
                    if not _coconut_match_kwargs:  #193 (line in Coconut source)
                        _coconut_match_check_7 = True  #193 (line in Coconut source)
            if _coconut_match_check_7:  #193 (line in Coconut source)
                style = _coconut_match_set_name_style  #193 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #193 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(  #193 (line in Coconut source)
                    xs, (applyStyle(style, x) for x in xs))  #194 (line in Coconut source)

        if not _coconut_match_check_7:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #196 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #196 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_58  #196 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_59):  #196 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_59  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_7 = True  #196 (line in Coconut source)
            if _coconut_match_check_7:  #196 (line in Coconut source)
                style = _coconut_match_set_name_style  #196 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #196 (line in Coconut source)

                return T.cast(  #196 (line in Coconut source)
                    T.Any, tuple((applyStyle(style, x) for x in xs)))  #197 (line in Coconut source)

        if not _coconut_match_check_7:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #199 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #199 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_60  #199 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_61, T.Mapping):  #199 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_61  #199 (line in Coconut source)
                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                        _coconut_match_check_7 = True  #199 (line in Coconut source)
            if _coconut_match_check_7:  #199 (line in Coconut source)
                style = _coconut_match_set_name_style  #199 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #199 (line in Coconut source)

                return T.cast(  #199 (line in Coconut source)
                    T.Any, rebuild(xs, ((k, applyStyle(style, x)) for k, x in xs.items())))  #200 (line in Coconut source)

        if not _coconut_match_check_7:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #202 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #202 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_62  #202 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_63  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_7 = True  #202 (line in Coconut source)
            if _coconut_match_check_7:  #202 (line in Coconut source)
                style = _coconut_match_set_name_style  #202 (line in Coconut source)
                func = _coconut_match_set_name_func  #202 (line in Coconut source)
                if callable(func):  #202 (line in Coconut source)

                    return T.cast(T.Any, lambda x: applyStyle(style, func(x)))  #202 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut_match_check_7 = False  #202 (line in Coconut source)

        if not _coconut_match_check_7:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #203 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_64  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_7 = True  #203 (line in Coconut source)
            if _coconut_match_check_7:  #203 (line in Coconut source)
                x = _coconut_match_set_name_x  #203 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasStyle", x)  #203 (line in Coconut source)



        if _coconut_match_check_7 is False:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyStyle[A]', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def applyAttr(attribute: T.Any, x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #206 (line in Coconut source)
    """
    applyAttr :: (AttributeClass a, HasStyle d) => a -> d -> d
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(applyStyle)(attributeToStyle(Attribute(attribute)), x)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyAttr)  #206 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def applyMAttr(kind: type, attribute: Measured[T.Any], x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #213 (line in Coconut source)
    """
    applyMAttr :: (AttributeClass a, HasStyle d) => Measured n a -> d -> d
    -- with the type that the attribute will have
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(applyStyle)(attributeToStyle(MAttribute(kind, attribute)), x)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyMAttr)  #213 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def applyTAttr(attribute: T.Any, x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #221 (line in Coconut source)
    """
    applyTAttr :: (AttributeClass a, Transformable a, HasStyle d) => a -> d -> d
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(applyStyle)(attributeToStyle(TAttribute(attribute)), x)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyTAttr)  #221 (line in Coconut source)


__all__ = [  #228 (line in Coconut source)
    "Attribute_",  #229 (line in Coconut source)
    "Attribute",  #230 (line in Coconut source)
    "MAttribute",  #231 (line in Coconut source)
    "TAttribute",  #232 (line in Coconut source)
    "attributeType",  #233 (line in Coconut source)
    "unmeasureAttribute",  #234 (line in Coconut source)
    "unwrapAttribute",  #235 (line in Coconut source)
    "Style",  #236 (line in Coconut source)
    "attributeToStyle",  #237 (line in Coconut source)
    "getAttr",  #238 (line in Coconut source)
    "unmeasureAttrs",  #239 (line in Coconut source)
    "atAttr",  #240 (line in Coconut source)
    "atMAttr",  #241 (line in Coconut source)
    "atTAttr",  #242 (line in Coconut source)
    "applyStyle",  #243 (line in Coconut source)
    "applyAttr",  #244 (line in Coconut source)
    "applyMAttr",  #245 (line in Coconut source)
    "applyTAttr"]  #246 (line in Coconut source)

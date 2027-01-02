#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x46175dac

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Internal/AST.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Internal.AST: GraphQL's documents and schemas, as trees, and the
text of each. Names are strs. In Haskell, a tree's type says whether it has
been checked; here, what the parser gives and what's been validated have the
same types, except that a Selection can only be an InlineFragment or a Spread,
and a Value a VariableValue, before it is.

Anything with a name that has to be unique is in a frozendict, by that name.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #15 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #16 (line in Coconut source)
from prelude.Data.Aeson import encode as _encode  #16 (line in Coconut source)
import prelude.Data.Aeson as _A  #17 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import Position  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import Ref  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import asError  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import at  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import quoted  #18 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #26 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #26 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import each  #26 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #26 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failedAll  #26 (line in Coconut source)


# Text, in which everything after a newline can be indented at once:

@_coconut_tco  #37 (line in Coconut source)
def _indented(text: str) -> str:  #37 (line in Coconut source)
    return _coconut_tail_call_of(text.replace)("\n", "\n  ")  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #37 (line in Coconut source)


def _block(items: _coconut.typing.Iterable[str]) -> str:  #40 (line in Coconut source)
    return (" {" + _indented("".join(["\n" + x for x in items])) + "\n}")  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #40 (line in Coconut source)


def _arguments(items: _coconut.typing.Sequence[str]) -> str:  #45 (line in Coconut source)
    return "(" + ", ".join(items) + ")" if items else ""  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arguments)  #45 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def render(x: T.Any) -> str:  #48 (line in Coconut source)
    """
    render :: RenderGQL a => a -> ByteString
    -- as GraphQL writes it, which any of the types here define as __renderGQL__
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(x.__renderGQL__)()  #53 (line in Coconut source)


# Values:

#: data ScalarValue = Int Int | Float Double | String Text | Boolean Bool | Value Value
#: -- which are Python's own here, or JSON for a scalar type of your own
if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #48 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    ScalarValue = _coconut.TypeAliasType("ScalarValue", '_coconut.typing.Union[int, float, str, bool, _A.Value]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    ScalarValue = _coconut_type_alias('ScalarValue', '_coconut.typing.Union[int, float, str, bool, _A.Value]', _coconut.globals())  #60 (line in Coconut source)



class _coconut_union_Value(_coconut.union_base):  #63 (line in Coconut source)
    """
    data Value (stage :: Stage) where
      ResolvedVariable :: Ref FieldName -> Variable VALID -> Value CONST
      VariableValue    :: Ref FieldName -> Value RAW
      Object           :: Object stage -> Value stage
      List             :: [Value stage] -> Value stage
      Enum             :: TypeName -> Value stage
      Scalar           :: ScalarValue -> Value stage
      Null             :: Value stage
    """  #73 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ResolvedVariable], _coconut.typing.Type[VariableValue], _coconut.typing.Type[Object], _coconut.typing.Type[List], _coconut.typing.Type[Enum], _coconut.typing.Type[Scalar], _coconut.typing.Type[Null]], ...]]'  #63 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        _coconut_union_variants = ('ResolvedVariable', 'VariableValue', 'Object', 'List', 'Enum', 'Scalar', 'Null')  #63 (line in Coconut source)

    if TYPE_CHECKING:  #83 (line in Coconut source)
        @_coconut_tco  #83 (line in Coconut source)
        def __renderGQL__(self: Value) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #83 (line in Coconut source)
                if _coconut.isinstance(self, Object) or _coconut.isinstance(self, List) or _coconut.isinstance(self, Enum) or _coconut.isinstance(self, Scalar) or _coconut.isinstance(self, Null):  #83 (line in Coconut source)
                    pass  #83 (line in Coconut source)
                elif _coconut.isinstance(self, ResolvedVariable):  #83 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = self[0]  #83 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Ref, 2)[0] or Ref):  #83 (line in Coconut source)
                        pass  #83 (line in Coconut source)
                    else:  #83 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #83 (line in Coconut source)
                elif _coconut.isinstance(self, VariableValue):  #83 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = self[0]  #83 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Ref, 2)[0] or Ref):  #83 (line in Coconut source)
                        pass  #83 (line in Coconut source)
                    else:  #83 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #83 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #86 (line in Coconut source)
            if _coconut.isinstance(self, ResolvedVariable) and _coconut.isinstance(self.ref, Ref) and _coconut.bool():  #85 (line in Coconut source)
                _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(Ref)(self.ref))[0]  #85 (line in Coconut source)
                return "$" + _coconut_case_name_0  #85 (line in Coconut source)
            if _coconut.isinstance(self, VariableValue) and _coconut.isinstance(self.ref, Ref) and _coconut.bool():  #86 (line in Coconut source)
                _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(Ref)(self.ref))[0]  #86 (line in Coconut source)
                return "$" + _coconut_case_name_1 + " "  #86 (line in Coconut source)
            if _coconut.isinstance(self, Object):  #87 (line in Coconut source)
                fields = self.fields  #88 (line in Coconut source)
                return ("{ " + ", ".join(  #88 (line in Coconut source)
                        [f"{k}: {x.__renderGQL__()}" for k, x in fields.items()]  #89 (line in Coconut source)
                    ) + " }"  #90 (line in Coconut source)
                    if fields  #91 (line in Coconut source)
                    else "{}")  #92 (line in Coconut source)
            if _coconut.isinstance(self, List):  #94 (line in Coconut source)
                items = self.items  #94 (line in Coconut source)
                return "[" + ", ".join([x.__renderGQL__() for x in items]) + "]"  #94 (line in Coconut source)
            if _coconut.isinstance(self, Enum):  #95 (line in Coconut source)
                _coconut_case_name_2 = self.name  #95 (line in Coconut source)
                return _coconut_case_name_2  #95 (line in Coconut source)
            if _coconut.isinstance(self, Scalar):  #96 (line in Coconut source)
                _coconut_case_x_0 = self.value  #96 (line in Coconut source)
                return _scalar(_coconut_case_x_0)  #96 (line in Coconut source)
            if _coconut.isinstance(self, Null):  #97 (line in Coconut source)
                return "null"  #97 (line in Coconut source)

            raise _coconut.NotImplementedError  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        @_coconut_tco  #83 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #83 (line in Coconut source)
        def __renderGQL__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #83 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #83 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
            if not TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #83 (line in Coconut source)
            if not _coconut_match_check_0:  #85 (line in Coconut source)
                if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, ResolvedVariable):  #85 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is ResolvedVariable and _coconut.len(_coconut_match_temp_1) == 2 else _coconut_match_data_fields(_coconut_match_temp_1, ResolvedVariable, 'ResolvedVariable', 2)  #85 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #85 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #85 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_3, Ref if TYPE_CHECKING or _coconut_type(Ref) is _coconut_type else _coconut_checkable(Ref)):  #85 (line in Coconut source)
                                _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                                if _coconut_match_temp_0 is not None:  #85 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_0[0]  #85 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                        _coconut_match_check_0 = True  #85 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #85 (line in Coconut source)
                                    _coconut_match_check_0 = None  #85 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_3, Ref, 'Ref', 2, ())  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    name = _coconut_match_set_name_name  #85 (line in Coconut source)

                    return "$" + name  #85 (line in Coconut source)

            if not _coconut_match_check_0:  #86 (line in Coconut source)
                if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, VariableValue):  #86 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is VariableValue and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, VariableValue, 'VariableValue', 1)  #86 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #86 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #86 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_6 or _coconut.isinstance(_coconut_match_temp_6, Ref if TYPE_CHECKING or _coconut_type(Ref) is _coconut_type else _coconut_checkable(Ref))):  #86 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Ref, 'Ref', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #86 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #86 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_7[0]  #86 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                        _coconut_match_check_0 = True  #86 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #86 (line in Coconut source)
                                    _coconut_match_check_0 = None  #86 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_6, Ref, 'Ref', 2, ())  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    name = _coconut_match_set_name_name  #86 (line in Coconut source)

                    return "$" + name + " "  #86 (line in Coconut source)

            if not _coconut_match_check_0:  #87 (line in Coconut source)
                if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Object):  #87 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Object and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Object, 'Object', 1)  #87 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #87 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_9[0]  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #87 (line in Coconut source)

                    return ("{ " + ", ".join(  #88 (line in Coconut source)
                            [f"{k}: {x.__renderGQL__()}" for k, x in fields.items()]  #89 (line in Coconut source)
                        ) + " }"  #90 (line in Coconut source)
                        if fields  #91 (line in Coconut source)
                        else "{}")  #92 (line in Coconut source)

            if not _coconut_match_check_0:  #94 (line in Coconut source)
                if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, List):  #94 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is List and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, List, 'List', 1)  #94 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #94 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_11[0]  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_0 = True  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    items = _coconut_match_set_name_items  #94 (line in Coconut source)

                    return "[" + ", ".join([x.__renderGQL__() for x in items]) + "]"  #94 (line in Coconut source)

            if not _coconut_match_check_0:  #95 (line in Coconut source)
                if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Enum):  #95 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Enum and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Enum, 'Enum', 1)  #95 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #95 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_13[0]  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_0 = True  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)
                    name = _coconut_match_set_name_name  #95 (line in Coconut source)

                    return name  #95 (line in Coconut source)

            if not _coconut_match_check_0:  #96 (line in Coconut source)
                if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #96 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Scalar):  #96 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Scalar and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Scalar, 'Scalar', 1)  #96 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #96 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_15[0]  #96 (line in Coconut source)
                            if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)
                    x = _coconut_match_set_name_x  #96 (line in Coconut source)

                    return _coconut_tail_call_of(_scalar)(x)  #96 (line in Coconut source)

            if not _coconut_match_check_0:  #97 (line in Coconut source)
                if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #97 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Null):  #97 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Null and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, Null, 'Null', 0)  #97 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #97 (line in Coconut source)
                            if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)

                    return "null"  #97 (line in Coconut source)


            if not _coconut_match_check_0:  #83 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __renderGQL__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #83 (line in Coconut source)




    if TYPE_CHECKING:  #99 (line in Coconut source)
        @_coconut_tco  #99 (line in Coconut source)
        def __toJSON__(self: Value) -> _A.Value:  # pyright: ignore[reportGeneralTypeIssues]  #99 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #99 (line in Coconut source)
                if _coconut.isinstance(self, ResolvedVariable) or _coconut.isinstance(self, Object) or _coconut.isinstance(self, List) or _coconut.isinstance(self, Enum) or _coconut.isinstance(self, Scalar) or _coconut.isinstance(self, Null):  #99 (line in Coconut source)
                    pass  #99 (line in Coconut source)
                elif _coconut.isinstance(self, VariableValue):  #99 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = self[0]  #99 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(Ref, 2)[0] or Ref):  #99 (line in Coconut source)
                        pass  #99 (line in Coconut source)
                    else:  #99 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #99 (line in Coconut source)
                else:  #99 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #99 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
            if _coconut.isinstance(self, ResolvedVariable):  #101 (line in Coconut source)
                variable = self.variable  #101 (line in Coconut source)
                return toJSON(  #101 (line in Coconut source)
                    fromMaybe(Null(), variable.variableValue))  #102 (line in Coconut source)
            if _coconut.isinstance(self, VariableValue) and _coconut.isinstance(self.ref, Ref) and _coconut.bool():  #104 (line in Coconut source)
                _coconut_case_name_3 = _coconut.data_fields_tuple(_coconut.fields_of(Ref)(self.ref))[0]  #104 (line in Coconut source)
                return _A.String(f"($ref:{_coconut_case_name_3})")  #104 (line in Coconut source)
            if _coconut.isinstance(self, Object):  #105 (line in Coconut source)
                fields = self.fields  #105 (line in Coconut source)
                return _A.Object(  #105 (line in Coconut source)
                    {k: x.__toJSON__() for k, x in fields.items()})  #106 (line in Coconut source)
            if _coconut.isinstance(self, List):  #108 (line in Coconut source)
                items = self.items  #108 (line in Coconut source)
                return _A.Array(tuple((x.__toJSON__() for x in items)))  #108 (line in Coconut source)
            if _coconut.isinstance(self, Enum):  #109 (line in Coconut source)
                _coconut_case_name_4 = self.name  #109 (line in Coconut source)
                return _A.String(_coconut_case_name_4)  #109 (line in Coconut source)
            if _coconut.isinstance(self, Scalar):  #110 (line in Coconut source)
                _coconut_case_x_1 = self.value  #110 (line in Coconut source)
                return toJSON(_coconut_case_x_1)  #110 (line in Coconut source)
            if _coconut.isinstance(self, Null):  #111 (line in Coconut source)
                return _A.Null()  #111 (line in Coconut source)


            raise _coconut.NotImplementedError  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        @_coconut_tco  #99 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_A.Value'}, classdict=_coconut.locals())  #99 (line in Coconut source)
        def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #99 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #99 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #99 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #99 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #99 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #99 (line in Coconut source)
            if not _coconut_match_check_1:  #101 (line in Coconut source)
                if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #101 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, ResolvedVariable):  #101 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is ResolvedVariable and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, ResolvedVariable, 'ResolvedVariable', 2)  #101 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #101 (line in Coconut source)
                            _coconut_match_set_name_variable = _coconut_match_temp_19[1]  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_1 = True  #101 (line in Coconut source)
                if _coconut_match_check_1:  #101 (line in Coconut source)
                    variable = _coconut_match_set_name_variable  #101 (line in Coconut source)

                    return _coconut_tail_call_of(toJSON)(  #101 (line in Coconut source)
                        fromMaybe(Null(), variable.variableValue))  #102 (line in Coconut source)

            if not _coconut_match_check_1:  #104 (line in Coconut source)
                if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #104 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, VariableValue):  #104 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is VariableValue and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, VariableValue, 'VariableValue', 1)  #104 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #104 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21[0]  #104 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_22, Ref if TYPE_CHECKING or _coconut_type(Ref) is _coconut_type else _coconut_checkable(Ref)):  #104 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                                if _coconut_match_temp_23 is not None:  #104 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_23[0]  #104 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                        _coconut_match_check_1 = True  #104 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #104 (line in Coconut source)
                                    _coconut_match_check_1 = None  #104 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_22, Ref, 'Ref', 2, ())  #104 (line in Coconut source)
                if _coconut_match_check_1:  #104 (line in Coconut source)
                    name = _coconut_match_set_name_name  #104 (line in Coconut source)

                    return _coconut_tail_call_of(_A.String)(f"($ref:{name})")  #104 (line in Coconut source)

            if not _coconut_match_check_1:  #105 (line in Coconut source)
                if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Object):  #105 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Object and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Object, 'Object', 1)  #105 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #105 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_25[0]  #105 (line in Coconut source)
                            if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                _coconut_match_check_1 = True  #105 (line in Coconut source)
                if _coconut_match_check_1:  #105 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #105 (line in Coconut source)

                    return _coconut_tail_call_of(_A.Object)(  #105 (line in Coconut source)
                        {k: x.__toJSON__() for k, x in fields.items()})  #106 (line in Coconut source)

            if not _coconut_match_check_1:  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, List):  #108 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is List and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, List, 'List', 1)  #108 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #108 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_27[0]  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_1 = True  #108 (line in Coconut source)
                if _coconut_match_check_1:  #108 (line in Coconut source)
                    items = _coconut_match_set_name_items  #108 (line in Coconut source)

                    return _coconut_tail_call_of(_A.Array)(tuple((x.__toJSON__() for x in items)))  #108 (line in Coconut source)

            if not _coconut_match_check_1:  #109 (line in Coconut source)
                if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, Enum):  #109 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Enum and _coconut.len(_coconut_match_temp_28) == 1 else _coconut_match_data_fields(_coconut_match_temp_28, Enum, 'Enum', 1)  #109 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #109 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_29[0]  #109 (line in Coconut source)
                            if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                _coconut_match_check_1 = True  #109 (line in Coconut source)
                if _coconut_match_check_1:  #109 (line in Coconut source)
                    name = _coconut_match_set_name_name  #109 (line in Coconut source)

                    return _coconut_tail_call_of(_A.String)(name)  #109 (line in Coconut source)

            if not _coconut_match_check_1:  #110 (line in Coconut source)
                if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Scalar):  #110 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Scalar and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, Scalar, 'Scalar', 1)  #110 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #110 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[0]  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_1 = True  #110 (line in Coconut source)
                if _coconut_match_check_1:  #110 (line in Coconut source)
                    x = _coconut_match_set_name_x  #110 (line in Coconut source)

                    return _coconut_tail_call_of(toJSON)(x)  #110 (line in Coconut source)

            if not _coconut_match_check_1:  #111 (line in Coconut source)
                if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, Null):  #111 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Null and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, Null, 'Null', 0)  #111 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_1 = True  #111 (line in Coconut source)
                if _coconut_match_check_1:  #111 (line in Coconut source)

                    return _coconut_tail_call_of(_A.Null)()  #111 (line in Coconut source)



            if not _coconut_match_check_1:  #99 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #99 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #63 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Value = _coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #63 (line in Coconut source)
class ResolvedVariable(_coconut_union_Value, _coconut.NamedTuple("ResolvedVariable", [("ref", 'Ref'), ("variable", 'Variable')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('ref', 'variable')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        ref: Ref  #74 (line in Coconut source)
        variable: Variable  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref, variable,) = _coconut.data_field_getters(2)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref', 'variable'))  #74 (line in Coconut source)
class VariableValue(_coconut_union_Value, _coconut.NamedTuple("VariableValue", [("ref", 'Ref')]), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('ref',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        ref: Ref  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ref,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ref',))  #75 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.NamedTuple("Object", [("fields", 'T.Mapping[str, Value]')]), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('fields',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        fields: T.Mapping[str, Value]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fields,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fields',))  #76 (line in Coconut source)
class List(_coconut_union_Value, _coconut.NamedTuple("List", [("items", '_coconut.typing.Sequence[Value]')]), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('items',)  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        items: _coconut.typing.Sequence[Value]  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #77 (line in Coconut source)
class Enum(_coconut_union_Value, _coconut.NamedTuple("Enum", [("name", 'str')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('name',)  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        name: str  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #78 (line in Coconut source)
class Scalar(_coconut_union_Value, _coconut.NamedTuple("Scalar", [("value", 'ScalarValue')]), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('value',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        value: ScalarValue  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #79 (line in Coconut source)
class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ()  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    Value: _coconut.typing.TypeAlias = ResolvedVariable | VariableValue | Object | List | Enum | Scalar | Null  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (ResolvedVariable, VariableValue, Object, List, Enum, Scalar, Null)  #63 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #63 (line in Coconut source)
    Value = _coconut_union_Value  #63 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def _scalar(x: ScalarValue) -> str:  #114 (line in Coconut source)
    """Any kind of Scalar."""  #115 (line in Coconut source)
    _coconut_case_match_to_0 = x  #116 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #117 (line in Coconut source)
    if TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #117 (line in Coconut source)
    if _coconut_case_match_to_0 is True:  #117 (line in Coconut source)
        _coconut_case_match_check_0 = True  #117 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
        return "true"  #117 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
        if _coconut_case_match_to_0 is False:  #118 (line in Coconut source)
            _coconut_case_match_check_0 = True  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
            return "false"  #118 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #119 (line in Coconut source)
            assert x is not True and x is not False  #119 (line in Coconut source)
        if (isinstance)(_coconut_case_match_to_0, _A.Value):  #119 (line in Coconut source)
            _coconut_case_match_check_0 = True  #119 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                assert _coconut.isinstance(x, _A.Value)  #119 (line in Coconut source)
            return _coconut_tail_call_of(_encode(x).decode)("utf-8")  #119 (line in Coconut source)
    return _coconut_tail_call_of(show)(x)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scalar)  #114 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    def replaceValue(v: _A.Value) -> Value:  #123 (line in Coconut source)
        """
    replaceValue :: Value -> Value a
    -- JSON as a GraphQL value
    """  #123 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #123 (line in Coconut source)
            if _coconut.isinstance(v, _coconut.unhandled_data_type(_A.Object, 1)[0] or _A.Object) or _coconut.isinstance(v, _coconut.unhandled_data_type(_A.Array, 1)[0] or _A.Array) or _coconut.isinstance(v, _coconut.unhandled_data_type(_A.String, 1)[0] or _A.String) or _coconut.isinstance(v, _coconut.unhandled_data_type(_A.Number, 1)[0] or _A.Number) or _coconut.isinstance(v, _coconut.unhandled_data_type(_A.Bool, 1)[0] or _A.Bool) or _coconut.isinstance(v, _coconut.unhandled_data_type(_A.Null, 0)[0] or _A.Null):  #123 (line in Coconut source)
                pass  #123 (line in Coconut source)
            else:  #123 (line in Coconut source)
                _coconut.match_must_be_total(v)  #123 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _A.Object, '_A.Object', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _A.Array, '_A.Array', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _A.Number, '_A.Number', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, _A.Bool, '_A.Bool', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, _A.Null, '_A.Null', 0)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        if _coconut.isinstance(v, _A.Object):  #129 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(_A.Object)(v))[0]  #129 (line in Coconut source)
            return Object(  #129 (line in Coconut source)
                frozendict({k: replaceValue(x) for k, x in fields.items()}))  #130 (line in Coconut source)
        if _coconut.isinstance(v, _A.Array):  #132 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(_A.Array)(v))[0]  #132 (line in Coconut source)
            return List([replaceValue(x) for x in items])  #132 (line in Coconut source)
        if _coconut.isinstance(v, _A.String):  #133 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(v))[0]  #133 (line in Coconut source)
            return Scalar(text)  #133 (line in Coconut source)
        if _coconut.isinstance(v, _A.Number):  #134 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(_A.Number)(v))[0]  #134 (line in Coconut source)
            return Scalar(decodeScientific(n))  #134 (line in Coconut source)
        if _coconut.isinstance(v, _A.Bool):  #135 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(_A.Bool)(v))[0]  #135 (line in Coconut source)
            return Scalar(b)  #135 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_A.Null, _coconut.typing.cast(_A.Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #136 (line in Coconut source)
        if _coconut.is_instance(v, _coconut_case_instance_0):  #136 (line in Coconut source)
            return Null()  #136 (line in Coconut source)


        raise _coconut.NotImplementedError  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    @_coconut_match_params('1 v', {"v": '_A.Value', "return": 'Value'})  #123 (line in Coconut source)
    def replaceValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """
    replaceValue :: Value -> Value a
    -- JSON as a GraphQL value
    """  #123 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not _coconut_match_check_2:  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #129 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_34, _A.Object):  #129 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, _A.Object, '_A.Object', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_35[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_2 = True  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #129 (line in Coconut source)
                        _coconut_match_check_2 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_34, _A.Object, '_A.Object', 1, ())  #129 (line in Coconut source)
            if _coconut_match_check_2:  #129 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #129 (line in Coconut source)

                return Object(  #129 (line in Coconut source)
                    frozendict({k: replaceValue(x) for k, x in fields.items()}))  #130 (line in Coconut source)

        if not _coconut_match_check_2:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #132 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_36, _A.Array):  #132 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, _A.Array, '_A.Array', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_37[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_2 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #132 (line in Coconut source)
                        _coconut_match_check_2 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_36, _A.Array, '_A.Array', 1, ())  #132 (line in Coconut source)
            if _coconut_match_check_2:  #132 (line in Coconut source)
                items = _coconut_match_set_name_items  #132 (line in Coconut source)

                return List([replaceValue(x) for x in items])  #132 (line in Coconut source)

        if not _coconut_match_check_2:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_38, _A.String):  #133 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_39[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_2 = True  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #133 (line in Coconut source)
                        _coconut_match_check_2 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_38, _A.String, '_A.String', 1, ())  #133 (line in Coconut source)
            if _coconut_match_check_2:  #133 (line in Coconut source)
                text = _coconut_match_set_name_text  #133 (line in Coconut source)

                return Scalar(text)  #133 (line in Coconut source)

        if not _coconut_match_check_2:  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #134 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_40, _A.Number):  #134 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, _A.Number, '_A.Number', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_41[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_2 = True  #134 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #134 (line in Coconut source)
                        _coconut_match_check_2 = None  #134 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_40, _A.Number, '_A.Number', 1, ())  #134 (line in Coconut source)
            if _coconut_match_check_2:  #134 (line in Coconut source)
                n = _coconut_match_set_name_n  #134 (line in Coconut source)

                return Scalar(decodeScientific(n))  #134 (line in Coconut source)

        if not _coconut_match_check_2:  #135 (line in Coconut source)
            if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #135 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_42, _A.Bool):  #135 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, _A.Bool, '_A.Bool', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #135 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_43[0]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_2 = True  #135 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #135 (line in Coconut source)
                        _coconut_match_check_2 = None  #135 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_42, _A.Bool, '_A.Bool', 1, ())  #135 (line in Coconut source)
            if _coconut_match_check_2:  #135 (line in Coconut source)
                b = _coconut_match_set_name_b  #135 (line in Coconut source)

                return Scalar(b)  #135 (line in Coconut source)

        if not _coconut_match_check_2:  #136 (line in Coconut source)
            if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #136 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_44, _A.Null):  #136 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, _A.Null, '_A.Null', 0)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_2 = True  #136 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #136 (line in Coconut source)
                        _coconut_match_check_2 = None  #136 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_44, _A.Null, '_A.Null', 0, ())  #136 (line in Coconut source)
            if _coconut_match_check_2:  #136 (line in Coconut source)

                return Null()  #136 (line in Coconut source)



        if not _coconut_match_check_2:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def replaceValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #123 (line in Coconut source)




def decodeScientific(n: T.Any) -> ScalarValue:  #139 (line in Coconut source)
    """
    decodeScientific :: Scientific -> ScalarValue
    -- an int, if it is one
    """  #143 (line in Coconut source)
    return n if (_coconut.isinstance)(n, int) else int(n) if n == n // 1 else float(n)  #144 (line in Coconut source)


# Collections by name:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeScientific)  #139 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def fromElems(  #150 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_X_0],  #151 (line in Coconut source)
    name: _coconut.typing.Callable[[_coconut_typevar_X_0], str],  #152 (line in Coconut source)
    collision: _coconut.typing.Callable[[_coconut_typevar_X_0], GQLError]  #153 (line in Coconut source)
    ) -> GQLResult[T.Mapping[str, _coconut_typevar_X_0]]:  #154 (line in Coconut source)
    """
    fromElems :: (MonadError GQLError m, FromList m map k a) => [a] -> m (map k a)
    -- by their names, or the errors for all those that are there twice
    """  #158 (line in Coconut source)
    groups: T.Mapping[str, _coconut.typing.Sequence[_coconut_typevar_X_0]] = collectby(name, xs)  #159 (line in Coconut source)
    errors = [collision(x) for same in groups.values() if len(same) > 1 for x in same]  #160 (line in Coconut source)
    if errors:  #161 (line in Coconut source)
        return _coconut_tail_call_of(failedAll)(errors)  #162 (line in Coconut source)
    return _coconut_tail_call_of(Success)(frozendict({k: same[0] for k, same in groups.items()}))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromElems)  #150 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def merged(  #166 (line in Coconut source)
    these: T.Mapping[str, _coconut_typevar_X_1],  #167 (line in Coconut source)
    those: T.Mapping[str, _coconut_typevar_X_1],  #168 (line in Coconut source)
    name: _coconut.typing.Callable[[_coconut_typevar_X_1], str],  #169 (line in Coconut source)
    collision: _coconut.typing.Callable[[_coconut_typevar_X_1], GQLError]  #170 (line in Coconut source)
    ) -> GQLResult[T.Mapping[str, _coconut_typevar_X_1]]:  #171 (line in Coconut source)
    """
    (<:>) :: (Merge (HistoryT m) a, Monad m) => a -> a -> m a
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(fromElems)([*these.values(), *those.values()], name, collision)  #175 (line in Coconut source)


# Types of fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merged)  #166 (line in Coconut source)


class _coconut_union_TypeWrapper(_coconut.union_base):  #181 (line in Coconut source)
    """
    data TypeWrapper = TypeList TypeWrapper Bool | BaseType Bool
    -- whether something is a list, and if it has to be there
    """  #185 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    if TYPE_CHECKING:  #181 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TypeList], _coconut.typing.Type[BaseType]], ...]]'  #181 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TypeWrapper]]'  #181 (line in Coconut source)
    else:  #181 (line in Coconut source)
        _coconut_union_variants = ('TypeList', 'BaseType')  #181 (line in Coconut source)

    def isNullable(self: TypeWrapper) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #190 (line in Coconut source)
        return not self.required  #190 (line in Coconut source)


    @_coconut_tco  #192 (line in Coconut source)
    def toNullable(self: TypeWrapper) -> TypeWrapper:  # pyright: ignore[reportGeneralTypeIssues]  #192 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(required=False)  #192 (line in Coconut source)


    def around(self: TypeWrapper, name: str) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #194 (line in Coconut source)
        return (  #195 (line in Coconut source)
            f"[{self.elem.around(name)}]" if (_coconut.isinstance)(self, TypeList) else name  #196 (line in Coconut source)
            ) + ("!" if self.required else "")  #197 (line in Coconut source)


    @_coconut_tco  #199 (line in Coconut source)
    def isSubtype(self: TypeWrapper, other: TypeWrapper) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #199 (line in Coconut source)
        """Whether anything of this type is also of the other."""  #200 (line in Coconut source)
        _coconut_case_match_to_1 = (self, other)  #201 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #202 (line in Coconut source)
        if not TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #202 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #202 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #202 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #202 (line in Coconut source)
                _coconut_match_set_name_r1 = _coconut.unmatched  #202 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #202 (line in Coconut source)
                _coconut_match_set_name_r2 = _coconut.unmatched  #202 (line in Coconut source)
                x = _coconut.unmatched  #202 (line in Coconut source)
                r1 = _coconut.unmatched  #202 (line in Coconut source)
                y = _coconut.unmatched  #202 (line in Coconut source)
                r2 = _coconut.unmatched  #202 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #202 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_case_match_to_1[0]  #202 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_case_match_to_1[1]  #202 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_46, TypeList)) and (_coconut.isinstance(_coconut_match_temp_47, TypeList)):  #202 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is TypeList and _coconut.len(_coconut_match_temp_46) == 2 else _coconut_match_data_fields(_coconut_match_temp_46, TypeList, 'TypeList', 2)  #202 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is TypeList and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, TypeList, 'TypeList', 2)  #202 (line in Coconut source)
                    if (_coconut_match_temp_48 is not None) and (_coconut_match_temp_49 is not None):  #202 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_48[0]  #202 (line in Coconut source)
                        _coconut_match_set_name_r1 = _coconut_match_temp_48[1]  #202 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_49[0]  #202 (line in Coconut source)
                        _coconut_match_set_name_r2 = _coconut_match_temp_49[1]  #202 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #202 (line in Coconut source)
            if _coconut_case_match_check_1:  #202 (line in Coconut source)
                x = _coconut_match_set_name_x  #202 (line in Coconut source)
                r1 = _coconut_match_set_name_r1  #202 (line in Coconut source)
                y = _coconut_match_set_name_y  #202 (line in Coconut source)
                r2 = _coconut_match_set_name_r2  #202 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #202 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TypeList(x, r1), TypeList(y, r2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #202 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                return r1 >= r2 and x.isSubtype(y)  #202 (line in Coconut source)
            else:  #202 (line in Coconut source)
                _coconut_tail_operand_0 = r1 >= r2  #202 (line in Coconut source)
                if not _coconut_tail_operand_0:  #202 (line in Coconut source)
                    return _coconut_tail_operand_0  #202 (line in Coconut source)
                return _coconut_tail_call_of(x.isSubtype)(y)  #202 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #203 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #203 (line in Coconut source)
                if TYPE_CHECKING:  #203 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #203 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #203 (line in Coconut source)
                    _coconut_match_set_name_r1 = _coconut.unmatched  #203 (line in Coconut source)
                    _coconut_match_set_name_r2 = _coconut.unmatched  #203 (line in Coconut source)
                    r1 = _coconut.unmatched  #203 (line in Coconut source)
                    r2 = _coconut.unmatched  #203 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #203 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_case_match_to_1[0]  #203 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_case_match_to_1[1]  #203 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_50, BaseType)) and (_coconut.isinstance(_coconut_match_temp_51, BaseType)):  #203 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is BaseType and _coconut.len(_coconut_match_temp_50) == 1 else _coconut_match_data_fields(_coconut_match_temp_50, BaseType, 'BaseType', 1)  #203 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is BaseType and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, BaseType, 'BaseType', 1)  #203 (line in Coconut source)
                        if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_53 is not None):  #203 (line in Coconut source)
                            _coconut_match_set_name_r1 = _coconut_match_temp_52[0]  #203 (line in Coconut source)
                            _coconut_match_set_name_r2 = _coconut_match_temp_53[0]  #203 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #203 (line in Coconut source)
                if _coconut_case_match_check_1:  #203 (line in Coconut source)
                    r1 = _coconut_match_set_name_r1  #203 (line in Coconut source)
                    r2 = _coconut_match_set_name_r2  #203 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #203 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (BaseType(r1), BaseType(r2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #203 (line in Coconut source)
                return r1 >= r2  #203 (line in Coconut source)
        return False  #204 (line in Coconut source)


    #: mkBaseType :: TypeWrapper

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #181 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TypeWrapper = _coconut.class_named(_coconut_py_str('TypeWrapper'))(_coconut_union_TypeWrapper)  #181 (line in Coconut source)
class TypeList(_coconut_union_TypeWrapper, _coconut.NamedTuple("TypeList", [("elem", 'TypeWrapper'), ("required", 'bool')]), _coconut.union_variant):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ('elem', 'required')  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        elem: TypeWrapper  #186 (line in Coconut source)
        required: bool  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elem, required,) = _coconut.data_field_getters(2)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elem', 'required'))  #186 (line in Coconut source)
class BaseType(_coconut_union_TypeWrapper, _coconut.NamedTuple("BaseType", [("required", 'bool')]), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('required',)  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        required: bool  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (required,) = _coconut.data_field_getters(1)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('required',))  #187 (line in Coconut source)

if TYPE_CHECKING:  #181 (line in Coconut source)
    TypeWrapper: _coconut.typing.TypeAlias = TypeList | BaseType  #181 (line in Coconut source)
else:  #181 (line in Coconut source)
    _coconut_union_TypeWrapper.__union_variants__ = (TypeList, BaseType)  #181 (line in Coconut source)
    _coconut_union_TypeWrapper.__union__ = _coconut_union_TypeWrapper  #181 (line in Coconut source)
    TypeWrapper = _coconut_union_TypeWrapper  #181 (line in Coconut source)

mkBaseType: TypeWrapper = BaseType(True)  #208 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #208 (line in Coconut source)

#: mkMaybeType :: TypeWrapper
mkMaybeType: TypeWrapper = BaseType(False)  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)


class TypeRef(_coconut.NamedTuple("TypeRef", [("typeConName", 'str'), ("typeWrappers", 'TypeWrapper')])):  #214 (line in Coconut source)
    """
    data TypeRef = TypeRef {typeConName :: TypeName, typeWrappers :: TypeWrapper}
    """  #217 (line in Coconut source)
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('typeConName', 'typeWrappers')  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        typeConName: str  #214 (line in Coconut source)
        typeWrappers: TypeWrapper  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (typeConName, typeWrappers,) = _coconut.data_field_getters(2)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)
    def __new__(cls, typeConName: str, typeWrappers: TypeWrapper=mkBaseType):  #214 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (typeConName, typeWrappers))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #214 (line in Coconut source)
        _field_defaults = {"typeWrappers": __new__.__defaults__[0]}  #214 (line in Coconut source)

    @_coconut_tco  #218 (line in Coconut source)
    def __renderGQL__(self) -> str:  #218 (line in Coconut source)
        return _coconut_tail_call_of(self.typeWrappers.around)(self.typeConName)  #218 (line in Coconut source)


    @_coconut_tco  #220 (line in Coconut source)
    def isNullable(self) -> bool:  #220 (line in Coconut source)
        return _coconut_tail_call_of(self.typeWrappers.isNullable)()  #220 (line in Coconut source)


    @_coconut_tco  #222 (line in Coconut source)
    def isSubtype(self, other: TypeRef) -> bool:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            return (self.typeConName == other.typeConName  #223 (line in Coconut source)
                and self.typeWrappers.isSubtype(other.typeWrappers))  #224 (line in Coconut source)
        else:  #223 (line in Coconut source)
            _coconut_tail_operand_1 = self.typeConName == other.typeConName  #223 (line in Coconut source)
            if not _coconut_tail_operand_1:  #224 (line in Coconut source)
                return _coconut_tail_operand_1  #224 (line in Coconut source)
            return _coconut_tail_call_of(self.typeWrappers.isSubtype)(other.typeWrappers)  #224 (line in Coconut source)



    # Arguments and directives:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('typeConName', 'typeWrappers'))  #222 (line in Coconut source)

class Argument(_coconut.NamedTuple("Argument", [("argumentPosition", 'Position'), ("argumentName", 'str'), ("argumentValue", 'Value')])):  #231 (line in Coconut source)
    """
    data Argument valid = Argument
      {argumentPosition :: Position, argumentName :: FieldName, argumentValue :: Value valid}
    """  #235 (line in Coconut source)
    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('argumentPosition', 'argumentName', 'argumentValue')  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        argumentPosition: Position  #231 (line in Coconut source)
        argumentName: str  #231 (line in Coconut source)
        argumentValue: Value  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (argumentPosition, argumentName, argumentValue,) = _coconut.data_field_getters(3)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)

    def __renderGQL__(self) -> str:  #236 (line in Coconut source)
        return f"{self.argumentName}: {render(self.argumentValue)}"  #236 (line in Coconut source)


    @_coconut_tco  #238 (line in Coconut source)
    def nameCollision(self) -> GQLError:  #238 (line in Coconut source)
        return _coconut_tail_call_of(at)(  #238 (line in Coconut source)
            "There can Be only One Argument Named " + quoted(self.argumentName),  #239 (line in Coconut source)
            self.argumentPosition)  #240 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('argumentPosition', 'argumentName', 'argumentValue'))  #238 (line in Coconut source)

if TYPE_CHECKING:  #244 (line in Coconut source)
    Arguments = _coconut.TypeAliasType("Arguments", 'T.Mapping[str, Argument]')  # type: _coconut.typing.TypeAlias  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    Arguments = _coconut_type_alias('Arguments', 'T.Mapping[str, Argument]', _coconut.globals())  #244 (line in Coconut source)



@_coconut_tco  #247 (line in Coconut source)
def toArguments(xs: _coconut.typing.Iterable[Argument]) -> GQLResult[Arguments]:  #247 (line in Coconut source)
    return _coconut_tail_call_of(fromElems)(xs, ((lambda _coconut_obj: _coconut_obj.argumentName) if TYPE_CHECKING else _coconut.operator.attrgetter("argumentName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toArguments)  #247 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _argument_values(args: Arguments) -> str:  #251 (line in Coconut source)
    return _coconut_tail_call_of(_arguments)(  #252 (line in Coconut source)
        [render(x) for x in args.values() if not (_coconut.isinstance)(x.argumentValue, Null)])  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_argument_values)  #251 (line in Coconut source)


class Directive(_coconut.NamedTuple("Directive", [("directivePosition", 'Position'), ("directiveName", 'str'), ("directiveArgs", 'Arguments')])):  #257 (line in Coconut source)
    """
    data Directive s = Directive
      {directivePosition :: Position, directiveName :: FieldName, directiveArgs :: Arguments s}
    """  #265 (line in Coconut source)

    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('directivePosition', 'directiveName', 'directiveArgs')  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        directivePosition: Position  #257 (line in Coconut source)
        directiveName: str  #257 (line in Coconut source)
        directiveArgs: Arguments  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (directivePosition, directiveName, directiveArgs,) = _coconut.data_field_getters(3)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)

    def __renderGQL__(self) -> str:  #267 (line in Coconut source)
        return ("@" + self.directiveName + _argument_values(self.directiveArgs))  #268 (line in Coconut source)


    @_coconut_tco  #271 (line in Coconut source)
    def nameCollision(self) -> GQLError:  #271 (line in Coconut source)
        return _coconut_tail_call_of(asError)(  #271 (line in Coconut source)
            f'The directive {quoted("@" + self.directiveName)} can only be used once at his location.')  #272 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('directivePosition', 'directiveName', 'directiveArgs'))  #271 (line in Coconut source)

if TYPE_CHECKING:  #276 (line in Coconut source)
    Directives = _coconut.TypeAliasType("Directives", 'T.Mapping[str, Directive]')  # type: _coconut.typing.TypeAlias  #276 (line in Coconut source)
else:  #276 (line in Coconut source)
    Directives = _coconut_type_alias('Directives', 'T.Mapping[str, Directive]', _coconut.globals())  #276 (line in Coconut source)



@_coconut_tco  #279 (line in Coconut source)
def toDirectives(xs: _coconut.typing.Iterable[Directive]) -> GQLResult[Directives]:  #279 (line in Coconut source)
    return _coconut_tail_call_of(fromElems)(xs, ((lambda _coconut_obj: _coconut_obj.directiveName) if TYPE_CHECKING else _coconut.operator.attrgetter("directiveName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDirectives)  #279 (line in Coconut source)


def _directives(xs: Directives) -> str:  #283 (line in Coconut source)
    return "".join([" " + render(x) for x in xs.values()])  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directives)  #283 (line in Coconut source)


def _visible_directives(xs: Directives) -> str:  #286 (line in Coconut source)
    """All but those that have done what they're for when the document has been validated."""  #287 (line in Coconut source)
    return "".join(  #288 (line in Coconut source)
        [" " + render(x)  #289 (line in Coconut source)
        for x in xs.values()  #290 (line in Coconut source)
        if x.directiveName not in ("include", "skip")])  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_visible_directives)  #286 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def lookupDeprecated(xs: Directives) -> Maybe[Directive]:  #295 (line in Coconut source)
    """
    lookupDeprecated :: Directives s -> Maybe (Directive s)
    """  #298 (line in Coconut source)
    if "deprecated" in xs:  #299 (line in Coconut source)
        return _coconut_tail_call_of(Just)(xs["deprecated"])  #299 (line in Coconut source)
    return nothing  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupDeprecated)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def lookupDeprecatedReason(x: Directive) -> Maybe[str]:  #302 (line in Coconut source)
    """
    lookupDeprecatedReason :: Directive s -> Maybe Description
    """  #305 (line in Coconut source)
    _coconut_case_match_to_2 = x.directiveArgs.get("reason")  #306 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #307 (line in Coconut source)
    if TYPE_CHECKING:  #307 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #307 (line in Coconut source)
    if _coconut_case_match_to_2 is None:  #307 (line in Coconut source)
        _coconut_case_match_check_2 = True  #307 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #307 (line in Coconut source)
        return nothing  #307 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #308 (line in Coconut source)
        if not TYPE_CHECKING:  #308 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.isinstance(_coconut_case_match_to_2, Argument)  #308 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #308 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Argument)):  #308 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Argument and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, Argument, 'Argument', 3)  #308 (line in Coconut source)
                if _coconut_match_temp_54 is not None:  #308 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54[2]  #308 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_55, Null):  #308 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is Null and _coconut.len(_coconut_match_temp_55) == 0 else _coconut_match_data_fields(_coconut_match_temp_55, Null, 'Null', 0)  #308 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #308 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #308 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #308 (line in Coconut source)
            return nothing  #308 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #309 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1:  #309 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #309 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  #309 (line in Coconut source)
                text = _coconut.unmatched  #309 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, Argument)):  #309 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Argument and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, Argument, 'Argument', 3)  #309 (line in Coconut source)
                if _coconut_match_temp_57 is not None:  #309 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57[2]  #309 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, Scalar):  #309 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is Scalar and _coconut.len(_coconut_match_temp_58) == 1 else _coconut_match_data_fields(_coconut_match_temp_58, Scalar, 'Scalar', 1)  #309 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #309 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_59[0]  #309 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #309 (line in Coconut source)
            if _coconut_case_match_check_2:  #309 (line in Coconut source)
                text = _coconut_match_set_name_text  #309 (line in Coconut source)
            if _coconut_case_match_check_2 and not ((_coconut.isinstance)(text, str)):  #309 (line in Coconut source)
                _coconut_case_match_check_2 = False  #309 (line in Coconut source)

        if _coconut_case_match_check_2 is True:  #309 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                assert (_coconut.isinstance)(text, str)  #309 (line in Coconut source)
            return _coconut_tail_call_of(Just)(str(text))  #309 (line in Coconut source)
    return _coconut_tail_call_of(Just)("can't read deprecated Reason Value")  #310 (line in Coconut source)


#: data DirectiveLocation = LOCATION_QUERY | …
#: -- a str here, in the order in which the parser tries them
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupDeprecatedReason)  #302 (line in Coconut source)


directiveLocations: _coconut.typing.Sequence[str] = [  #315 (line in Coconut source)
    "FIELD_DEFINITION",  #316 (line in Coconut source)
    "FRAGMENT_DEFINITION",  #317 (line in Coconut source)
    "FRAGMENT_SPREAD",  #318 (line in Coconut source)
    "INLINE_FRAGMENT",  #319 (line in Coconut source)
    "ARGUMENT_DEFINITION",  #320 (line in Coconut source)
    "INTERFACE",  #321 (line in Coconut source)
    "ENUM_VALUE",  #322 (line in Coconut source)
    "INPUT_OBJECT",  #323 (line in Coconut source)
    "INPUT_FIELD_DEFINITION",  #324 (line in Coconut source)
    "SCHEMA",  #325 (line in Coconut source)
    "SCALAR",  #326 (line in Coconut source)
    "OBJECT",  #327 (line in Coconut source)
    "QUERY",  #328 (line in Coconut source)
    "MUTATION",  #329 (line in Coconut source)
    "SUBSCRIPTION",  #330 (line in Coconut source)
    "UNION",  #331 (line in Coconut source)
    "ENUM",  #332 (line in Coconut source)
    "FIELD"]  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #315 (line in Coconut source)

if TYPE_CHECKING:  #336 (line in Coconut source)
    DirectiveLocation = _coconut.TypeAliasType("DirectiveLocation", 'str')  # type: _coconut.typing.TypeAlias  #336 (line in Coconut source)
else:  #336 (line in Coconut source)
    DirectiveLocation = _coconut_type_alias('DirectiveLocation', 'str', _coconut.globals())  #336 (line in Coconut source)



class DirectiveDefinition(_coconut.NamedTuple("DirectiveDefinition", [("directiveDefinitionName", 'str'), ("directiveDefinitionDescription", 'Maybe[str]'), ("directiveDefinitionArgs", 'ArgumentsDefinition'), ("directiveDefinitionLocations", '_coconut.typing.Sequence[DirectiveLocation]')])):  #339 (line in Coconut source)
    """
    data DirectiveDefinition s = DirectiveDefinition
      { directiveDefinitionName :: FieldName,
        directiveDefinitionDescription :: Maybe Description,
        directiveDefinitionArgs :: ArgumentsDefinition s,
        directiveDefinitionLocations :: [DirectiveLocation] }
    """  #351 (line in Coconut source)

    __slots__ = ()  #339 (line in Coconut source)
    _coconut_is_data = True  #339 (line in Coconut source)
    __match_args__ = ('directiveDefinitionName', 'directiveDefinitionDescription', 'directiveDefinitionArgs', 'directiveDefinitionLocations')  #339 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #339 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #339 (line in Coconut source)
    def __eq__(self, other):  #339 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #339 (line in Coconut source)
    def __hash__(self):  #339 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #339 (line in Coconut source)
    if not TYPE_CHECKING:  #339 (line in Coconut source)
        directiveDefinitionName: str  #339 (line in Coconut source)
        directiveDefinitionDescription: Maybe[str]  #339 (line in Coconut source)
        directiveDefinitionArgs: ArgumentsDefinition  #339 (line in Coconut source)
        directiveDefinitionLocations: _coconut.typing.Sequence[DirectiveLocation]  #339 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #339 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #339 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #339 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #339 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #339 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (directiveDefinitionName, directiveDefinitionDescription, directiveDefinitionArgs, directiveDefinitionLocations,) = _coconut.data_field_getters(4)  #339 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #339 (line in Coconut source)

    def __renderGQL__(self) -> str:  #353 (line in Coconut source)
        return (f"directive @{self.directiveDefinitionName}{_definitions(self.directiveDefinitionArgs)} on "  #354 (line in Coconut source)
            + " | ".join(self.directiveDefinitionLocations)  #355 (line in Coconut source)
            + "\n")  #356 (line in Coconut source)


    @_coconut_tco  #359 (line in Coconut source)
    def nameCollision(self) -> GQLError:  #359 (line in Coconut source)
        return _coconut_tail_call_of(asError)(  #359 (line in Coconut source)
            f"There can Be only One DirectiveDefinition Named {quoted(self.directiveDefinitionName)}.")  #360 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('directiveDefinitionName', 'directiveDefinitionDescription', 'directiveDefinitionArgs', 'directiveDefinitionLocations'))  #359 (line in Coconut source)

if TYPE_CHECKING:  #364 (line in Coconut source)
    DirectivesDefinition = _coconut.TypeAliasType("DirectivesDefinition", 'T.Mapping[str, DirectiveDefinition]')  # type: _coconut.typing.TypeAlias  #364 (line in Coconut source)
else:  #364 (line in Coconut source)
    DirectivesDefinition = _coconut_type_alias('DirectivesDefinition', 'T.Mapping[str, DirectiveDefinition]', _coconut.globals())  #364 (line in Coconut source)



@_coconut_tco  #367 (line in Coconut source)
def toDirectivesDefinition(  #367 (line in Coconut source)
    xs: _coconut.typing.Iterable[DirectiveDefinition]  #368 (line in Coconut source)
    ) -> GQLResult[DirectivesDefinition]:  #369 (line in Coconut source)
    return _coconut_tail_call_of(fromElems)(xs, ((lambda _coconut_obj: _coconut_obj.directiveDefinitionName) if TYPE_CHECKING else _coconut.operator.attrgetter("directiveDefinitionName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #370 (line in Coconut source)


# Fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDirectivesDefinition)  #367 (line in Coconut source)


class _coconut_union_FieldContent(_coconut.union_base):  #376 (line in Coconut source)
    """
    data FieldContent cat s = DefaultInputValue (Value s) | FieldArgs (ArgumentsDefinition s)
    -- what comes with an input's field, or with an output's
    """  #380 (line in Coconut source)
    __slots__ = ()  #376 (line in Coconut source)
    if TYPE_CHECKING:  #376 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DefaultInputValue], _coconut.typing.Type[FieldArgs]], ...]]'  #376 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FieldContent]]'  #376 (line in Coconut source)
    else:  #376 (line in Coconut source)
        _coconut_union_variants = ('DefaultInputValue', 'FieldArgs')  #376 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FieldContent = _coconut.class_named(_coconut_py_str('FieldContent'))(_coconut_union_FieldContent)  #376 (line in Coconut source)
class DefaultInputValue(_coconut_union_FieldContent, _coconut.NamedTuple("DefaultInputValue", [("defaultInputValue", 'Value')]), _coconut.union_variant):  #381 (line in Coconut source)
    __slots__ = ()  #381 (line in Coconut source)
    _coconut_is_data = True  #381 (line in Coconut source)
    __match_args__ = ('defaultInputValue',)  #381 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #381 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #381 (line in Coconut source)
    def __eq__(self, other):  #381 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #381 (line in Coconut source)
    def __hash__(self):  #381 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #381 (line in Coconut source)
    if not TYPE_CHECKING:  #381 (line in Coconut source)
        defaultInputValue: Value  #381 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #381 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #381 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #381 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #381 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #381 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (defaultInputValue,) = _coconut.data_field_getters(1)  #381 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #381 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('defaultInputValue',))  #381 (line in Coconut source)
class FieldArgs(_coconut_union_FieldContent, _coconut.NamedTuple("FieldArgs", [("fieldArgsDef", 'ArgumentsDefinition')]), _coconut.union_variant):  #382 (line in Coconut source)
    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ('fieldArgsDef',)  #382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #382 (line in Coconut source)
    def __eq__(self, other):  #382 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #382 (line in Coconut source)
    def __hash__(self):  #382 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        fieldArgsDef: ArgumentsDefinition  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldArgsDef,) = _coconut.data_field_getters(1)  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldArgsDef',))  #382 (line in Coconut source)


if TYPE_CHECKING:  #376 (line in Coconut source)
    FieldContent: _coconut.typing.TypeAlias = DefaultInputValue | FieldArgs  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    _coconut_union_FieldContent.__union_variants__ = (DefaultInputValue, FieldArgs)  #376 (line in Coconut source)
    _coconut_union_FieldContent.__union__ = _coconut_union_FieldContent  #376 (line in Coconut source)
    FieldContent = _coconut_union_FieldContent  #376 (line in Coconut source)

class FieldDefinition(_coconut.NamedTuple("FieldDefinition", [("fieldName", 'str'), ("fieldType", 'TypeRef'), ("fieldContent", 'Maybe[FieldContent]'), ("fieldDescription", 'Maybe[str]'), ("fieldDirectives", 'Directives')])):  #385 (line in Coconut source)
    """
    data FieldDefinition cat s = FieldDefinition
      { fieldName :: FieldName, fieldType :: TypeRef, fieldContent :: Maybe (FieldContent cat s),
        fieldDescription :: Maybe Description, fieldDirectives :: Directives s }
    -- of an object, or an argument
    """  #397 (line in Coconut source)

    __slots__ = ()  #385 (line in Coconut source)
    _coconut_is_data = True  #385 (line in Coconut source)
    __match_args__ = ('fieldName', 'fieldType', 'fieldContent', 'fieldDescription', 'fieldDirectives')  #385 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #385 (line in Coconut source)
    def __eq__(self, other):  #385 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #385 (line in Coconut source)
    def __hash__(self):  #385 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #385 (line in Coconut source)
    if not TYPE_CHECKING:  #385 (line in Coconut source)
        fieldName: str  #385 (line in Coconut source)
        fieldType: TypeRef  #385 (line in Coconut source)
        fieldContent: Maybe[FieldContent]  #385 (line in Coconut source)
        fieldDescription: Maybe[str]  #385 (line in Coconut source)
        fieldDirectives: Directives  #385 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #385 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #385 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #385 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #385 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #385 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldName, fieldType, fieldContent, fieldDescription, fieldDirectives,) = _coconut.data_field_getters(5)  #385 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #385 (line in Coconut source)
    def __new__(cls,  #385 (line in Coconut source)
        fieldName: str,  #386 (line in Coconut source)
        fieldType: TypeRef,  #387 (line in Coconut source)
        fieldContent: Maybe[FieldContent]=nothing,  #388 (line in Coconut source)
        fieldDescription: Maybe[str]=nothing,  #389 (line in Coconut source)
        fieldDirectives: Directives=frozendict()):  #390 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldName, fieldType, fieldContent, fieldDescription, fieldDirectives))  #385 (line in Coconut source)
    if not TYPE_CHECKING:  #385 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #385 (line in Coconut source)
        _field_defaults = {"fieldContent": __new__.__defaults__[0], "fieldDescription": __new__.__defaults__[1], "fieldDirectives": __new__.__defaults__[2]}  #385 (line in Coconut source)

    def __renderGQL__(self) -> str:  #399 (line in Coconut source)
        _coconut_where_args_0 = _definitions(fieldArguments(self))  #403 (line in Coconut source)
        _coconut_where_default_0 = (  #404 (line in Coconut source)
            " = " + render(self.fieldContent.x.defaultInputValue)  #405 (line in Coconut source)
            if (isinstance)(self.fieldContent, Just)  #406 (line in Coconut source)
            and (_coconut.isinstance)(self.fieldContent.x, DefaultInputValue)  #407 (line in Coconut source)
            else "")  #408 (line in Coconut source)

        return (self.fieldName + _coconut_where_args_0 + ": " + render(self.fieldType) +  #400 (line in Coconut source)
            _coconut_where_default_0 + _directives(self.fieldDirectives))  #401 (line in Coconut source)


    @_coconut_tco  #411 (line in Coconut source)
    def nameCollision(self) -> GQLError:  #411 (line in Coconut source)
        return _coconut_tail_call_of(asError)(  #411 (line in Coconut source)
            "There can Be only One field Named " + quoted(self.fieldName))  #412 (line in Coconut source)


    @_coconut_tco  #415 (line in Coconut source)
    def argumentCollision(self) -> GQLError:  #415 (line in Coconut source)
        return _coconut_tail_call_of(asError)(  #415 (line in Coconut source)
            "There can Be only One argument Named " + quoted(self.fieldName))  #416 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldName', 'fieldType', 'fieldContent', 'fieldDescription', 'fieldDirectives'))  #415 (line in Coconut source)

if TYPE_CHECKING:  #420 (line in Coconut source)
    FieldsDefinition = _coconut.TypeAliasType("FieldsDefinition", 'T.Mapping[str, FieldDefinition]')  # type: _coconut.typing.TypeAlias  #420 (line in Coconut source)
else:  #420 (line in Coconut source)
    FieldsDefinition = _coconut_type_alias('FieldsDefinition', 'T.Mapping[str, FieldDefinition]', _coconut.globals())  #420 (line in Coconut source)


#: -- each is a FieldDefinition, whose content can be a default
if TYPE_CHECKING:  #423 (line in Coconut source)
    ArgumentsDefinition = _coconut.TypeAliasType("ArgumentsDefinition", 'T.Mapping[str, FieldDefinition]')  # type: _coconut.typing.TypeAlias  #423 (line in Coconut source)
else:  #423 (line in Coconut source)
    ArgumentsDefinition = _coconut_type_alias('ArgumentsDefinition', 'T.Mapping[str, FieldDefinition]', _coconut.globals())  #423 (line in Coconut source)



@_coconut_tco  #426 (line in Coconut source)
def toFields(xs: _coconut.typing.Iterable[FieldDefinition]) -> GQLResult[FieldsDefinition]:  #426 (line in Coconut source)
    return _coconut_tail_call_of(fromElems)(xs, ((lambda _coconut_obj: _coconut_obj.fieldName) if TYPE_CHECKING else _coconut.operator.attrgetter("fieldName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFields)  #426 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def toArgumentsDefinition(xs: _coconut.typing.Iterable[FieldDefinition]) -> GQLResult[ArgumentsDefinition]:  #430 (line in Coconut source)
    return _coconut_tail_call_of(fromElems)(xs, ((lambda _coconut_obj: _coconut_obj.fieldName) if TYPE_CHECKING else _coconut.operator.attrgetter("fieldName")), ((lambda _coconut_obj: _coconut_obj.argumentCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("argumentCollision")))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toArgumentsDefinition)  #430 (line in Coconut source)


def fieldArguments(field: FieldDefinition) -> ArgumentsDefinition:  #434 (line in Coconut source)
    """
    fieldArguments :: FieldDefinition c s -> ArgumentsDefinition s
    """  #437 (line in Coconut source)
    _coconut_case_match_to_3 = field.fieldContent  #438 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #439 (line in Coconut source)
    if TYPE_CHECKING:  #439 (line in Coconut source)
        _coconut_match_set_name_args = _coconut.unmatched  #439 (line in Coconut source)
        args = _coconut.unmatched  #439 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #439 (line in Coconut source)
        _coconut_match_temp_60 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #439 (line in Coconut source)
        if _coconut_match_temp_60 is not None:  #439 (line in Coconut source)
            _coconut_match_temp_61 = _coconut_match_temp_60[0]  #439 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_61, FieldArgs):  #439 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is FieldArgs and _coconut.len(_coconut_match_temp_61) == 1 else _coconut_match_data_fields(_coconut_match_temp_61, FieldArgs, 'FieldArgs', 1)  #439 (line in Coconut source)
                if _coconut_match_temp_62 is not None:  #439 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_62[0]  #439 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #439 (line in Coconut source)
    if _coconut_case_match_check_3:  #439 (line in Coconut source)
        args = _coconut_match_set_name_args  #439 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #439 (line in Coconut source)
        return args  #439 (line in Coconut source)
    return {}  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldArguments)  #434 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def _definitions(args: ArgumentsDefinition) -> str:  #443 (line in Coconut source)
    return _coconut_tail_call_of(_arguments)(  #443 (line in Coconut source)
        [render(x) for x in args.values()])  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_definitions)  #443 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def _fields(fields: FieldsDefinition) -> str:  #448 (line in Coconut source)
    return _coconut_tail_call_of(_block)((render(x) for x in fields.values() if isNotSystemFieldName(x.fieldName)))  #449 (line in Coconut source)


# Names of GraphQL's own:


#: unitTypeName :: TypeName
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #448 (line in Coconut source)


unitTypeName = "Unit"  #456 (line in Coconut source)

#: unitFieldName :: FieldName
unitFieldName = "_"  #459 (line in Coconut source)

_system_types = {  #461 (line in Coconut source)
    "__Schema", "__Type", "__Directive", "__TypeKind", "__Field", "__DirectiveLocation",  #462 (line in Coconut source)
    "__InputValue", "__EnumValue", "String", "Float", "Int", "Boolean", "ID",}  #463 (line in Coconut source)


def isNotSystemTypeName(name: str) -> bool:  #467 (line in Coconut source)
    """
    isNotSystemTypeName :: TypeName -> Bool
    """  #470 (line in Coconut source)
    return name not in _system_types  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNotSystemTypeName)  #467 (line in Coconut source)


def isNotSystemFieldName(name: str) -> bool:  #474 (line in Coconut source)
    """
    isNotSystemFieldName :: FieldName -> Bool
    """  #477 (line in Coconut source)
    return name not in ("__typename", "__schema", "__type")  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNotSystemFieldName)  #474 (line in Coconut source)


def isValidName(name: str) -> bool:  #481 (line in Coconut source)
    """
    isValidName :: Name t -> Bool
    """  #484 (line in Coconut source)
    return (  #485 (line in Coconut source)
        all((c == "_" or c.isalpha() for c in name[:1]))  #486 (line in Coconut source)
        and all((c == "_" or c.isalpha() or c.isnumeric() for c in name[1:])))  #487 (line in Coconut source)


# Operations:

#: data OperationType = OPERATION_QUERY | OPERATION_SUBSCRIPTION | OPERATION_MUTATION
#: -- "query", "subscription", or "mutation"
if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValidName)  #481 (line in Coconut source)


if TYPE_CHECKING:  #495 (line in Coconut source)
    OperationType = _coconut.TypeAliasType("OperationType", 'str')  # type: _coconut.typing.TypeAlias  #495 (line in Coconut source)
else:  #495 (line in Coconut source)
    OperationType = _coconut_type_alias('OperationType', 'str', _coconut.globals())  #495 (line in Coconut source)


OPERATION_QUERY: OperationType = "query"  #497 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #497 (line in Coconut source)
OPERATION_MUTATION: OperationType = "mutation"  #498 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #498 (line in Coconut source)
OPERATION_SUBSCRIPTION: OperationType = "subscription"  #499 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #499 (line in Coconut source)


class Variable(_coconut.NamedTuple("Variable", [("variablePosition", 'Position'), ("variableName", 'str'), ("variableType", 'TypeRef'), ("variableValue", 'Maybe[Value]')])):  #502 (line in Coconut source)
    """
    data Variable stage = Variable
      { variablePosition :: Position, variableName :: FieldName, variableType :: TypeRef,
        variableValue :: VariableContent (CONST_OR_VALID stage) }
    -- with its default, if it has one, until it's been validated, and with its value then
    """  #513 (line in Coconut source)

    __slots__ = ()  #502 (line in Coconut source)
    _coconut_is_data = True  #502 (line in Coconut source)
    __match_args__ = ('variablePosition', 'variableName', 'variableType', 'variableValue')  #502 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #502 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #502 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #502 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #502 (line in Coconut source)
    def __eq__(self, other):  #502 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #502 (line in Coconut source)
    def __hash__(self):  #502 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #502 (line in Coconut source)
    if not TYPE_CHECKING:  #502 (line in Coconut source)
        variablePosition: Position  #502 (line in Coconut source)
        variableName: str  #502 (line in Coconut source)
        variableType: TypeRef  #502 (line in Coconut source)
        variableValue: Maybe[Value]  #502 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #502 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #502 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #502 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #502 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #502 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (variablePosition, variableName, variableType, variableValue,) = _coconut.data_field_getters(4)  #502 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #502 (line in Coconut source)

    @_coconut_tco  #515 (line in Coconut source)
    def nameCollision(self) -> GQLError:  #515 (line in Coconut source)
        return _coconut_tail_call_of(at)(  #515 (line in Coconut source)
            "There can Be only One Variable Named " + quoted(self.variableName),  #516 (line in Coconut source)
            self.variablePosition)  #517 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('variablePosition', 'variableName', 'variableType', 'variableValue'))  #515 (line in Coconut source)

if TYPE_CHECKING:  #521 (line in Coconut source)
    VariableDefinitions = _coconut.TypeAliasType("VariableDefinitions", 'T.Mapping[str, Variable]')  # type: _coconut.typing.TypeAlias  #521 (line in Coconut source)
else:  #521 (line in Coconut source)
    VariableDefinitions = _coconut_type_alias('VariableDefinitions', 'T.Mapping[str, Variable]', _coconut.globals())  #521 (line in Coconut source)



@_coconut_tco  #524 (line in Coconut source)
def toVariables(xs: _coconut.typing.Iterable[Variable]) -> GQLResult[VariableDefinitions]:  #524 (line in Coconut source)
    return _coconut_tail_call_of(fromElems)(xs, ((lambda _coconut_obj: _coconut_obj.variableName) if TYPE_CHECKING else _coconut.operator.attrgetter("variableName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toVariables)  #524 (line in Coconut source)


class Fragment(_coconut.NamedTuple("Fragment", [("fragmentName", 'str'), ("fragmentType", 'str'), ("fragmentPosition", 'Position'), ("fragmentSelection", 'Selections'), ("fragmentDirectives", 'Directives')])):  #528 (line in Coconut source)
    """
    data Fragment stage = Fragment
      { fragmentName :: FragmentName, fragmentType :: TypeName, fragmentPosition :: Position,
        fragmentSelection :: SelectionSet stage, fragmentDirectives :: Directives stage }
    """  #539 (line in Coconut source)

    __slots__ = ()  #528 (line in Coconut source)
    _coconut_is_data = True  #528 (line in Coconut source)
    __match_args__ = ('fragmentName', 'fragmentType', 'fragmentPosition', 'fragmentSelection', 'fragmentDirectives')  #528 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #528 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #528 (line in Coconut source)
    def __eq__(self, other):  #528 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #528 (line in Coconut source)
    def __hash__(self):  #528 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #528 (line in Coconut source)
    if not TYPE_CHECKING:  #528 (line in Coconut source)
        fragmentName: str  #528 (line in Coconut source)
        fragmentType: str  #528 (line in Coconut source)
        fragmentPosition: Position  #528 (line in Coconut source)
        fragmentSelection: Selections  #528 (line in Coconut source)
        fragmentDirectives: Directives  #528 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #528 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #528 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #528 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #528 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #528 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fragmentName, fragmentType, fragmentPosition, fragmentSelection, fragmentDirectives,) = _coconut.data_field_getters(5)  #528 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #528 (line in Coconut source)

    @_coconut_tco  #541 (line in Coconut source)
    def nameCollision(self) -> GQLError:  #541 (line in Coconut source)
        return _coconut_tail_call_of(at)(  #541 (line in Coconut source)
            f"There can be only one fragment named {quoted(self.fragmentName)}.",  #542 (line in Coconut source)
            self.fragmentPosition)  #543 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fragmentName', 'fragmentType', 'fragmentPosition', 'fragmentSelection', 'fragmentDirectives'))  #541 (line in Coconut source)

if TYPE_CHECKING:  #547 (line in Coconut source)
    Fragments = _coconut.TypeAliasType("Fragments", 'T.Mapping[str, Fragment]')  # type: _coconut.typing.TypeAlias  #547 (line in Coconut source)
else:  #547 (line in Coconut source)
    Fragments = _coconut_type_alias('Fragments', 'T.Mapping[str, Fragment]', _coconut.globals())  #547 (line in Coconut source)



@_coconut_tco  #550 (line in Coconut source)
def toFragments(xs: _coconut.typing.Iterable[Fragment]) -> GQLResult[Fragments]:  #550 (line in Coconut source)
    return _coconut_tail_call_of(fromElems)(xs, ((lambda _coconut_obj: _coconut_obj.fragmentName) if TYPE_CHECKING else _coconut.operator.attrgetter("fragmentName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #551 (line in Coconut source)


#: -- in the order in which they're asked for, in which a name can be there
#: --  more than once until they've been validated
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFragments)  #550 (line in Coconut source)


if TYPE_CHECKING:  #556 (line in Coconut source)
    Selections = _coconut.TypeAliasType("Selections", '_coconut.typing.Sequence[Selection]')  # type: _coconut.typing.TypeAlias  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    Selections = _coconut_type_alias('Selections', '_coconut.typing.Sequence[Selection]', _coconut.globals())  #556 (line in Coconut source)



class _coconut_union_SelectionContent(_coconut.union_base):  #559 (line in Coconut source)
    """
    data SelectionContent s where
      SelectionField :: SelectionContent s
      SelectionSet   :: SelectionSet s -> SelectionContent s
      UnionSelection ::
        {defaultSelection :: Maybe (SelectionSet VALID), conditionalSelections :: UnionSelection VALID} ->
        SelectionContent VALID
    """  #567 (line in Coconut source)
    __slots__ = ()  #559 (line in Coconut source)
    if TYPE_CHECKING:  #559 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SelectionField], _coconut.typing.Type[SelectionSet], _coconut.typing.Type[UnionSelection]], ...]]'  #559 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SelectionContent]]'  #559 (line in Coconut source)
    else:  #559 (line in Coconut source)
        _coconut_union_variants = ('SelectionField', 'SelectionSet', 'UnionSelection')  #559 (line in Coconut source)

    if TYPE_CHECKING:  #577 (line in Coconut source)
        @_coconut_tco  #577 (line in Coconut source)
        def __renderGQL__(self: SelectionContent) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #577 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #577 (line in Coconut source)
                if _coconut.isinstance(self, SelectionField) or _coconut.isinstance(self, SelectionSet) or _coconut.isinstance(self, UnionSelection):  #577 (line in Coconut source)
                    pass  #577 (line in Coconut source)
                else:  #577 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #577 (line in Coconut source)
            if _coconut.isinstance(self, SelectionField):  #579 (line in Coconut source)
                return ""  #579 (line in Coconut source)
            if _coconut.isinstance(self, SelectionSet):  #580 (line in Coconut source)
                selections = self.selections  #580 (line in Coconut source)
                return _block(map(render, selections))  #580 (line in Coconut source)
            if _coconut.isinstance(self, UnionSelection):  #581 (line in Coconut source)
                default = self.defaultSelection  #581 (line in Coconut source)
                tags = self.conditionalSelections  #581 (line in Coconut source)
                return _block([  #581 (line in Coconut source)
                    *map(render, fromMaybe((), default)),  #582 (line in Coconut source)
                    *map(render, sorted(tags.values(), key=((lambda _coconut_obj: _coconut_obj.unionTagName) if TYPE_CHECKING else _coconut.operator.attrgetter("unionTagName"))))])  #583 (line in Coconut source)


            raise _coconut.NotImplementedError  #577 (line in Coconut source)
    else:  #577 (line in Coconut source)
        @_coconut_tco  #577 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #577 (line in Coconut source)
        def __renderGQL__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #577 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #577 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #577 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #577 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #577 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #577 (line in Coconut source)
            if not _coconut_match_check_3:  #579 (line in Coconut source)
                if _coconut_match_args_len == 1:  #579 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #579 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, SelectionField):  #579 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is SelectionField and _coconut.len(_coconut_match_temp_63) == 0 else _coconut_match_data_fields(_coconut_match_temp_63, SelectionField, 'SelectionField', 0)  #579 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #579 (line in Coconut source)
                            if not _coconut_match_kwargs:  #579 (line in Coconut source)
                                _coconut_match_check_3 = True  #579 (line in Coconut source)
                if _coconut_match_check_3:  #579 (line in Coconut source)

                    return ""  #579 (line in Coconut source)

            if not _coconut_match_check_3:  #580 (line in Coconut source)
                if _coconut_match_args_len == 1:  #580 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[0]  #580 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_65, SelectionSet):  #580 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is SelectionSet and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, SelectionSet, 'SelectionSet', 1)  #580 (line in Coconut source)
                        if _coconut_match_temp_66 is not None:  #580 (line in Coconut source)
                            _coconut_match_set_name_selections = _coconut_match_temp_66[0]  #580 (line in Coconut source)
                            if not _coconut_match_kwargs:  #580 (line in Coconut source)
                                _coconut_match_check_3 = True  #580 (line in Coconut source)
                if _coconut_match_check_3:  #580 (line in Coconut source)
                    selections = _coconut_match_set_name_selections  #580 (line in Coconut source)

                    return _coconut_tail_call_of(_block)(map(render, selections))  #580 (line in Coconut source)

            if not _coconut_match_check_3:  #581 (line in Coconut source)
                if _coconut_match_args_len == 1:  #581 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #581 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, UnionSelection):  #581 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is UnionSelection and _coconut.len(_coconut_match_temp_67) == 2 else _coconut_match_data_fields(_coconut_match_temp_67, UnionSelection, 'UnionSelection', 2)  #581 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #581 (line in Coconut source)
                            _coconut_match_set_name_default = _coconut_match_temp_68[0]  #581 (line in Coconut source)
                            _coconut_match_set_name_tags = _coconut_match_temp_68[1]  #581 (line in Coconut source)
                            if not _coconut_match_kwargs:  #581 (line in Coconut source)
                                _coconut_match_check_3 = True  #581 (line in Coconut source)
                if _coconut_match_check_3:  #581 (line in Coconut source)
                    default = _coconut_match_set_name_default  #581 (line in Coconut source)
                    tags = _coconut_match_set_name_tags  #581 (line in Coconut source)

                    return _coconut_tail_call_of(_block)([  #581 (line in Coconut source)
                        *map(render, fromMaybe((), default)),  #582 (line in Coconut source)
                        *map(render, sorted(tags.values(), key=((lambda _coconut_obj: _coconut_obj.unionTagName) if TYPE_CHECKING else _coconut.operator.attrgetter("unionTagName"))))])  #583 (line in Coconut source)



            if _coconut_match_check_3 is False:  #577 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __renderGQL__', _coconut_match_args, _coconut_match_kwargs)  #577 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #559 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SelectionContent = _coconut.class_named(_coconut_py_str('SelectionContent'))(_coconut_union_SelectionContent)  #559 (line in Coconut source)
class SelectionField(_coconut_union_SelectionContent, _coconut.collections.namedtuple("SelectionField", ()), _coconut.union_variant):  #568 (line in Coconut source)
    __slots__ = ()  #568 (line in Coconut source)
    _coconut_is_data = True  #568 (line in Coconut source)
    __match_args__ = ()  #568 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #568 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #568 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #568 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #568 (line in Coconut source)
    def __eq__(self, other):  #568 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #568 (line in Coconut source)
    def __hash__(self):  #568 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #568 (line in Coconut source)
    if not TYPE_CHECKING:  #568 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #568 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #568 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #568 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #568 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #568 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #568 (line in Coconut source)

class SelectionSet(_coconut_union_SelectionContent, _coconut.NamedTuple("SelectionSet", [("selections", 'Selections')]), _coconut.union_variant):  #569 (line in Coconut source)
    __slots__ = ()  #569 (line in Coconut source)
    _coconut_is_data = True  #569 (line in Coconut source)
    __match_args__ = ('selections',)  #569 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #569 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #569 (line in Coconut source)
    def __eq__(self, other):  #569 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #569 (line in Coconut source)
    def __hash__(self):  #569 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #569 (line in Coconut source)
    if not TYPE_CHECKING:  #569 (line in Coconut source)
        selections: Selections  #569 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #569 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #569 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #569 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #569 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #569 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selections,) = _coconut.data_field_getters(1)  #569 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #569 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selections',))  #569 (line in Coconut source)

class UnionSelection(_coconut_union_SelectionContent, _coconut.NamedTuple("UnionSelection", [("defaultSelection", 'Maybe[Selections]'), ("conditionalSelections", 'T.Mapping[str, UnionTag]')]), _coconut.union_variant):  #571 (line in Coconut source)
    __slots__ = ()  #571 (line in Coconut source)
    _coconut_is_data = True  #571 (line in Coconut source)
    __match_args__ = ('defaultSelection', 'conditionalSelections')  #571 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #571 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #571 (line in Coconut source)
    def __eq__(self, other):  #571 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #571 (line in Coconut source)
    def __hash__(self):  #571 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #571 (line in Coconut source)
    if not TYPE_CHECKING:  #571 (line in Coconut source)
        defaultSelection: Maybe[Selections]  #571 (line in Coconut source)
        conditionalSelections: T.Mapping[str, UnionTag]  #571 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #571 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #571 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #571 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #571 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #571 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (defaultSelection, conditionalSelections,) = _coconut.data_field_getters(2)  #571 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #571 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('defaultSelection', 'conditionalSelections'))  #571 (line in Coconut source)

if TYPE_CHECKING:  #559 (line in Coconut source)
    SelectionContent: _coconut.typing.TypeAlias = SelectionField | SelectionSet | UnionSelection  #559 (line in Coconut source)
else:  #559 (line in Coconut source)
    _coconut_union_SelectionContent.__union_variants__ = (SelectionField, SelectionSet, UnionSelection)  #559 (line in Coconut source)
    _coconut_union_SelectionContent.__union__ = _coconut_union_SelectionContent  #559 (line in Coconut source)
    SelectionContent = _coconut_union_SelectionContent  #559 (line in Coconut source)

class UnionTag(_coconut.NamedTuple("UnionTag", [("unionTagName", 'str'), ("unionTagSelection", 'Selections')])):  #587 (line in Coconut source)
    """
    data UnionTag = UnionTag {unionTagName :: TypeName, unionTagSelection :: SelectionSet VALID}
    """  #590 (line in Coconut source)

    __slots__ = ()  #587 (line in Coconut source)
    _coconut_is_data = True  #587 (line in Coconut source)
    __match_args__ = ('unionTagName', 'unionTagSelection')  #587 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #587 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #587 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #587 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #587 (line in Coconut source)
    def __eq__(self, other):  #587 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #587 (line in Coconut source)
    def __hash__(self):  #587 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #587 (line in Coconut source)
    if not TYPE_CHECKING:  #587 (line in Coconut source)
        unionTagName: str  #587 (line in Coconut source)
        unionTagSelection: Selections  #587 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #587 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #587 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #587 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #587 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #587 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unionTagName, unionTagSelection,) = _coconut.data_field_getters(2)  #587 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #587 (line in Coconut source)

    def __renderGQL__(self) -> str:  #592 (line in Coconut source)
        return "... on " + self.unionTagName + _block(map(render, self.unionTagSelection))  #593 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unionTagName', 'unionTagSelection'))  #593 (line in Coconut source)

class _coconut_union_Selection(_coconut.union_base):  #596 (line in Coconut source)
    """
    data Selection s where
      Selection ::
        { selectionPosition :: Position, selectionAlias :: Maybe FieldName,
          selectionName :: FieldName, selectionArguments :: Arguments s,
          selectionDirectives :: Directives s, selectionContent :: SelectionContent s,
          selectionOrigin :: Maybe FragmentName } -> Selection s
      InlineFragment :: Fragment RAW -> Selection RAW
      Spread         :: Directives RAW -> Ref FragmentName -> Selection RAW
    -- Haskell's constructor Selection is a Field here
    """  #607 (line in Coconut source)

    __slots__ = ()  #596 (line in Coconut source)
    if TYPE_CHECKING:  #596 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Field], _coconut.typing.Type[InlineFragment], _coconut.typing.Type[Spread]], ...]]'  #596 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Selection]]'  #596 (line in Coconut source)
    else:  #596 (line in Coconut source)
        _coconut_union_variants = ('Field', 'InlineFragment', 'Spread')  #596 (line in Coconut source)

    if TYPE_CHECKING:  #623 (line in Coconut source)
        @_coconut_tco  #623 (line in Coconut source)
        def key(self: Selection) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #623 (line in Coconut source)
            """The name of its result."""  #623 (line in Coconut source)

            if _coconut.isinstance(self, Field) and _coconut.bool():  #626 (line in Coconut source)
                alias = self.selectionAlias  #626 (line in Coconut source)
                name = self.selectionName  #626 (line in Coconut source)
                return fromMaybe(name, alias)  #626 (line in Coconut source)
            return ""  #627 (line in Coconut source)

    else:  #623 (line in Coconut source)
        @_coconut_tco  #623 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #623 (line in Coconut source)
        def key(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #623 (line in Coconut source)
            """The name of its result."""  #623 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #623 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #623 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #623 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #623 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #623 (line in Coconut source)
            if not _coconut_match_check_4:  #626 (line in Coconut source)
                if _coconut_match_args_len == 1:  #626 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #626 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, Field):  #626 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_data_fields(_coconut_match_temp_69, Field, 'Field', 3, star=True)  #626 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #626 (line in Coconut source)
                            _coconut_match_set_name_alias = _coconut_match_temp_70[1]  #626 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_70[2]  #626 (line in Coconut source)
                            if not _coconut_match_kwargs:  #626 (line in Coconut source)
                                _coconut_match_check_4 = True  #626 (line in Coconut source)
                if _coconut_match_check_4:  #626 (line in Coconut source)
                    alias = _coconut_match_set_name_alias  #626 (line in Coconut source)
                    name = _coconut_match_set_name_name  #626 (line in Coconut source)

                    return _coconut_tail_call_of(fromMaybe)(name, alias)  #626 (line in Coconut source)

            if not _coconut_match_check_4:  #627 (line in Coconut source)
                if _coconut_match_args_len == 1:  #627 (line in Coconut source)
                    if not _coconut_match_kwargs:  #627 (line in Coconut source)
                        _coconut_match_check_4 = True  #627 (line in Coconut source)
                if _coconut_match_check_4:  #627 (line in Coconut source)

                    return ""  #627 (line in Coconut source)


            if _coconut_match_check_4 is False:  #623 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def key', _coconut_match_args, _coconut_match_kwargs)  #623 (line in Coconut source)




    if TYPE_CHECKING:  #629 (line in Coconut source)
        @_coconut_tco  #629 (line in Coconut source)
        def __renderGQL__(self: Selection) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #629 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #629 (line in Coconut source)
                if _coconut.isinstance(self, Field) or _coconut.isinstance(self, InlineFragment):  #629 (line in Coconut source)
                    pass  #629 (line in Coconut source)
                elif _coconut.isinstance(self, Spread):  #629 (line in Coconut source)
                    _coconut_exhaustiveness_field_3 = self[1]  #629 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Ref, 2)[0] or Ref):  #629 (line in Coconut source)
                        pass  #629 (line in Coconut source)
                    else:  #629 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #629 (line in Coconut source)
                else:  #629 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #629 (line in Coconut source)
            _coconut_case_fields_9 = _coconut_match_fields(None, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #635 (line in Coconut source)
            if _coconut.isinstance(self, Field):  #631 (line in Coconut source)
                args = self.selectionArguments  #632 (line in Coconut source)
                directives = self.selectionDirectives  #632 (line in Coconut source)
                content = self.selectionContent  #632 (line in Coconut source)
                _coconut_case_self_0 = self  #632 (line in Coconut source)
                return (_coconut_case_self_0.key() + _argument_values(args) + _visible_directives(directives)  #632 (line in Coconut source)
                    + render(content))  #633 (line in Coconut source)
            if _coconut.isinstance(self, Spread) and _coconut.isinstance(self.ref, Ref) and _coconut.bool():  #635 (line in Coconut source)
                name = _coconut.data_fields_tuple(_coconut.fields_of(Ref)(self.ref))[0]  #635 (line in Coconut source)
                return "..." + name  #635 (line in Coconut source)
            if _coconut.isinstance(self, InlineFragment):  #636 (line in Coconut source)
                fragment = self.fragment  #636 (line in Coconut source)
                return render(UnionTag(fragment.fragmentType, fragment.fragmentSelection))  #637 (line in Coconut source)


            raise _coconut.NotImplementedError  #629 (line in Coconut source)
    else:  #629 (line in Coconut source)
        @_coconut_tco  #629 (line in Coconut source)
        @_coconut_match_params('0 self', {"return": 'str'}, classdict=_coconut.locals())  #629 (line in Coconut source)
        def __renderGQL__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #629 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #629 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #629 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #629 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #629 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #629 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #629 (line in Coconut source)
            if not _coconut_match_check_5:  #631 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #631 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)):  #631 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #631 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Field):  #631 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_temp_71  #631 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Field and _coconut.len(_coconut_match_temp_71) == 7 else _coconut_match_data_fields(_coconut_match_temp_71, Field, 'Field', 7)  #631 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #631 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_72[3]  #631 (line in Coconut source)
                            _coconut_match_set_name_directives = _coconut_match_temp_72[4]  #631 (line in Coconut source)
                            _coconut_match_set_name_content = _coconut_match_temp_72[5]  #631 (line in Coconut source)
                            if not _coconut_match_kwargs:  #631 (line in Coconut source)
                                _coconut_match_check_5 = True  #631 (line in Coconut source)
                if _coconut_match_check_5:  #631 (line in Coconut source)
                    self = _coconut_match_set_name_self  #631 (line in Coconut source)
                    args = _coconut_match_set_name_args  #631 (line in Coconut source)
                    directives = _coconut_match_set_name_directives  #631 (line in Coconut source)
                    content = _coconut_match_set_name_content  #631 (line in Coconut source)

                    return (self.key() + _argument_values(args) + _visible_directives(directives)  #632 (line in Coconut source)
                        + render(content))  #633 (line in Coconut source)

            if not _coconut_match_check_5:  #635 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #635 (line in Coconut source)
                if _coconut_match_args_len == 1:  #635 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[0]  #635 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Spread):  #635 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Spread and _coconut.len(_coconut_match_temp_73) == 2 else _coconut_match_data_fields(_coconut_match_temp_73, Spread, 'Spread', 2)  #635 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #635 (line in Coconut source)
                            _coconut_match_temp_75 = _coconut_match_temp_74[1]  #635 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_75, Ref if TYPE_CHECKING or _coconut_type(Ref) is _coconut_type else _coconut_checkable(Ref)):  #635 (line in Coconut source)
                                _coconut_match_temp_76 = _coconut_match_fields(_coconut_match_temp_75, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #635 (line in Coconut source)
                                if _coconut_match_temp_76 is not None:  #635 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_76[0]  #635 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #635 (line in Coconut source)
                                        _coconut_match_check_5 = True  #635 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_76 is None:  #635 (line in Coconut source)
                                    _coconut_match_check_5 = None  #635 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_75, Ref, 'Ref', 2, ())  #635 (line in Coconut source)
                if _coconut_match_check_5:  #635 (line in Coconut source)
                    name = _coconut_match_set_name_name  #635 (line in Coconut source)

                    return "..." + name  #635 (line in Coconut source)

            if not _coconut_match_check_5:  #636 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #636 (line in Coconut source)
                if _coconut_match_args_len == 1:  #636 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[0]  #636 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_77, InlineFragment):  #636 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is InlineFragment and _coconut.len(_coconut_match_temp_77) == 1 else _coconut_match_data_fields(_coconut_match_temp_77, InlineFragment, 'InlineFragment', 1)  #636 (line in Coconut source)
                        if _coconut_match_temp_78 is not None:  #636 (line in Coconut source)
                            _coconut_match_set_name_fragment = _coconut_match_temp_78[0]  #636 (line in Coconut source)
                            if not _coconut_match_kwargs:  #636 (line in Coconut source)
                                _coconut_match_check_5 = True  #636 (line in Coconut source)
                if _coconut_match_check_5:  #636 (line in Coconut source)
                    fragment = _coconut_match_set_name_fragment  #636 (line in Coconut source)

                    return _coconut_tail_call_of(render)(UnionTag(fragment.fragmentType, fragment.fragmentSelection))  #637 (line in Coconut source)



            if not _coconut_match_check_5:  #629 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __renderGQL__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_3)  #629 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #596 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Selection = _coconut.class_named(_coconut_py_str('Selection'))(_coconut_union_Selection)  #596 (line in Coconut source)
class Field(_coconut_union_Selection, _coconut.NamedTuple("Field", [("selectionPosition", 'Position'), ("selectionAlias", 'Maybe[str]'), ("selectionName", 'str'), ("selectionArguments", 'Arguments'), ("selectionDirectives", 'Directives'), ("selectionContent", 'SelectionContent'), ("selectionOrigin", 'Maybe[str]')]), _coconut.union_variant):  #609 (line in Coconut source)
    __slots__ = ()  #609 (line in Coconut source)
    _coconut_is_data = True  #609 (line in Coconut source)
    __match_args__ = ('selectionPosition', 'selectionAlias', 'selectionName', 'selectionArguments', 'selectionDirectives', 'selectionContent', 'selectionOrigin')  #609 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #609 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #609 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #609 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #609 (line in Coconut source)
    def __eq__(self, other):  #609 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #609 (line in Coconut source)
    def __hash__(self):  #609 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #609 (line in Coconut source)
    if not TYPE_CHECKING:  #609 (line in Coconut source)
        selectionPosition: Position  #609 (line in Coconut source)
        selectionAlias: Maybe[str]  #609 (line in Coconut source)
        selectionName: str  #609 (line in Coconut source)
        selectionArguments: Arguments  #609 (line in Coconut source)
        selectionDirectives: Directives  #609 (line in Coconut source)
        selectionContent: SelectionContent  #609 (line in Coconut source)
        selectionOrigin: Maybe[str]  #609 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #609 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #609 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #609 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #609 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #609 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selectionPosition, selectionAlias, selectionName, selectionArguments, selectionDirectives, selectionContent, selectionOrigin,) = _coconut.data_field_getters(7)  #609 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #609 (line in Coconut source)
    def __new__(cls,  #609 (line in Coconut source)
        selectionPosition: Position,  #610 (line in Coconut source)
        selectionAlias: Maybe[str],  #611 (line in Coconut source)
        selectionName: str,  #612 (line in Coconut source)
        selectionArguments: Arguments,  #613 (line in Coconut source)
        selectionDirectives: Directives,  #614 (line in Coconut source)
        selectionContent: SelectionContent,  #615 (line in Coconut source)
        selectionOrigin: Maybe[str]=nothing):  #616 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (selectionPosition, selectionAlias, selectionName, selectionArguments, selectionDirectives, selectionContent, selectionOrigin))  #609 (line in Coconut source)
    if not TYPE_CHECKING:  #609 (line in Coconut source)
        _coconut_data_defaults = {6: __new__.__defaults__[0]}  #609 (line in Coconut source)
        _field_defaults = {"selectionOrigin": __new__.__defaults__[0]}  #609 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selectionPosition', 'selectionAlias', 'selectionName', 'selectionArguments', 'selectionDirectives', 'selectionContent', 'selectionOrigin'))  #609 (line in Coconut source)

class InlineFragment(_coconut_union_Selection, _coconut.NamedTuple("InlineFragment", [("fragment", 'Fragment')]), _coconut.union_variant):  #619 (line in Coconut source)
    __slots__ = ()  #619 (line in Coconut source)
    _coconut_is_data = True  #619 (line in Coconut source)
    __match_args__ = ('fragment',)  #619 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #619 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #619 (line in Coconut source)
    def __eq__(self, other):  #619 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #619 (line in Coconut source)
    def __hash__(self):  #619 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #619 (line in Coconut source)
    if not TYPE_CHECKING:  #619 (line in Coconut source)
        fragment: Fragment  #619 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #619 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #619 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #619 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #619 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #619 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fragment,) = _coconut.data_field_getters(1)  #619 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #619 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fragment',))  #619 (line in Coconut source)
class Spread(_coconut_union_Selection, _coconut.NamedTuple("Spread", [("directives", 'Directives'), ("ref", 'Ref')]), _coconut.union_variant):  #620 (line in Coconut source)
    __slots__ = ()  #620 (line in Coconut source)
    _coconut_is_data = True  #620 (line in Coconut source)
    __match_args__ = ('directives', 'ref')  #620 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #620 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #620 (line in Coconut source)
    def __eq__(self, other):  #620 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #620 (line in Coconut source)
    def __hash__(self):  #620 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #620 (line in Coconut source)
    if not TYPE_CHECKING:  #620 (line in Coconut source)
        directives: Directives  #620 (line in Coconut source)
        ref: Ref  #620 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #620 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #620 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #620 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #620 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #620 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (directives, ref,) = _coconut.data_field_getters(2)  #620 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #620 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('directives', 'ref'))  #620 (line in Coconut source)

if TYPE_CHECKING:  #596 (line in Coconut source)
    Selection: _coconut.typing.TypeAlias = Field | InlineFragment | Spread  #596 (line in Coconut source)
else:  #596 (line in Coconut source)
    _coconut_union_Selection.__union_variants__ = (Field, InlineFragment, Spread)  #596 (line in Coconut source)
    _coconut_union_Selection.__union__ = _coconut_union_Selection  #596 (line in Coconut source)
    Selection = _coconut_union_Selection  #596 (line in Coconut source)

class Operation(_coconut.NamedTuple("Operation", [("operationPosition", 'Position'), ("operationType", 'OperationType'), ("operationName", 'Maybe[str]'), ("operationArguments", 'VariableDefinitions'), ("operationDirectives", 'Directives'), ("operationSelection", 'Selections')])):  #640 (line in Coconut source)
    """
    data Operation s = Operation
      { operationPosition :: Position, operationType :: OperationType,
        operationName :: Maybe FieldName, operationArguments :: VariableDefinitions s,
        operationDirectives :: Directives s, operationSelection :: SelectionSet s }
    """  #653 (line in Coconut source)

    __slots__ = ()  #640 (line in Coconut source)
    _coconut_is_data = True  #640 (line in Coconut source)
    __match_args__ = ('operationPosition', 'operationType', 'operationName', 'operationArguments', 'operationDirectives', 'operationSelection')  #640 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #640 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #640 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #640 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #640 (line in Coconut source)
    def __eq__(self, other):  #640 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #640 (line in Coconut source)
    def __hash__(self):  #640 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #640 (line in Coconut source)
    if not TYPE_CHECKING:  #640 (line in Coconut source)
        operationPosition: Position  #640 (line in Coconut source)
        operationType: OperationType  #640 (line in Coconut source)
        operationName: Maybe[str]  #640 (line in Coconut source)
        operationArguments: VariableDefinitions  #640 (line in Coconut source)
        operationDirectives: Directives  #640 (line in Coconut source)
        operationSelection: Selections  #640 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #640 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #640 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #640 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #640 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #640 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (operationPosition, operationType, operationName, operationArguments, operationDirectives, operationSelection,) = _coconut.data_field_getters(6)  #640 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #640 (line in Coconut source)

    def __renderGQL__(self) -> str:  #655 (line in Coconut source)
        return (self.operationType  #656 (line in Coconut source)
            + maybe("", (_coconut_left_section(_coconut.operator.add, " ")), self.operationName)  #657 (line in Coconut source)
            + _visible_directives(self.operationDirectives)  #658 (line in Coconut source)
            + _block(map(render, self.operationSelection))  #659 (line in Coconut source)
            + "\n")  #660 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('operationPosition', 'operationType', 'operationName', 'operationArguments', 'operationDirectives', 'operationSelection'))  #655 (line in Coconut source)

@_coconut_tco  #664 (line in Coconut source)
def getOperationName(name: Maybe[str]) -> str:  #664 (line in Coconut source)
    """
    getOperationName :: Maybe FieldName -> TypeName
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)("AnonymousOperation", name)  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getOperationName)  #664 (line in Coconut source)


class ExecutableDocument(_coconut.NamedTuple("ExecutableDocument", [("inputVariables", 'T.Mapping[str, Value]'), ("operation", 'Operation'), ("fragments", 'Fragments')])):  #671 (line in Coconut source)
    """
    data ExecutableDocument = ExecutableDocument
      {inputVariables :: Variables, operation :: Operation RAW, fragments :: Fragments RAW}
    """  #679 (line in Coconut source)


    # Types:


    __slots__ = ()  #671 (line in Coconut source)
    _coconut_is_data = True  #671 (line in Coconut source)
    __match_args__ = ('inputVariables', 'operation', 'fragments')  #671 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #671 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #671 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #671 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #671 (line in Coconut source)
    def __eq__(self, other):  #671 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #671 (line in Coconut source)
    def __hash__(self):  #671 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #671 (line in Coconut source)
    if not TYPE_CHECKING:  #671 (line in Coconut source)
        inputVariables: T.Mapping[str, Value]  #671 (line in Coconut source)
        operation: Operation  #671 (line in Coconut source)
        fragments: Fragments  #671 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #671 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #671 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #671 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #671 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #671 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputVariables, operation, fragments,) = _coconut.data_field_getters(3)  #671 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #671 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputVariables', 'operation', 'fragments'))  #671 (line in Coconut source)

class ScalarDefinition(_coconut.NamedTuple("ScalarDefinition", [("validateValue", '_coconut.typing.Callable[[Value], T.Any]')])):  #685 (line in Coconut source)
    """
    newtype ScalarDefinition = ScalarDefinition {validateValue :: ValidValue -> Either Text ValidValue}
    """  #688 (line in Coconut source)
    __slots__ = ()  #685 (line in Coconut source)
    _coconut_is_data = True  #685 (line in Coconut source)
    __match_args__ = ('validateValue',)  #685 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #685 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #685 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #685 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #685 (line in Coconut source)
    if not TYPE_CHECKING:  #685 (line in Coconut source)
        validateValue: _coconut.typing.Callable[[Value], T.Any]  #685 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #685 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #685 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #685 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #685 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #685 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (validateValue,) = _coconut.data_field_getters(1)  #685 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #685 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #689 (line in Coconut source)
        return (_coconut.isinstance)(other, ScalarDefinition)  #689 (line in Coconut source)


    def __hash__(self) -> int:  #691 (line in Coconut source)
        return 0  #691 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('validateValue',))  #691 (line in Coconut source)

class EnumValue(_coconut.NamedTuple("EnumValue", [("enumName", 'str'), ("enumDescription", 'Maybe[str]'), ("enumDirectives", 'Directives')])):  #694 (line in Coconut source)
    """
    data DataEnumValue s = DataEnumValue
      {enumDescription :: Maybe Description, enumName :: TypeName, enumDirectives :: Directives s}
    """  #702 (line in Coconut source)
    __slots__ = ()  #694 (line in Coconut source)
    _coconut_is_data = True  #694 (line in Coconut source)
    __match_args__ = ('enumName', 'enumDescription', 'enumDirectives')  #694 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #694 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #694 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #694 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #694 (line in Coconut source)
    def __eq__(self, other):  #694 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #694 (line in Coconut source)
    def __hash__(self):  #694 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #694 (line in Coconut source)
    if not TYPE_CHECKING:  #694 (line in Coconut source)
        enumName: str  #694 (line in Coconut source)
        enumDescription: Maybe[str]  #694 (line in Coconut source)
        enumDirectives: Directives  #694 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #694 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #694 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #694 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #694 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #694 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (enumName, enumDescription, enumDirectives,) = _coconut.data_field_getters(3)  #694 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #694 (line in Coconut source)
    def __new__(cls,  #694 (line in Coconut source)
        enumName: str,  #695 (line in Coconut source)
        enumDescription: Maybe[str]=nothing,  #696 (line in Coconut source)
        enumDirectives: Directives=frozendict()):  #697 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (enumName, enumDescription, enumDirectives))  #694 (line in Coconut source)
    if not TYPE_CHECKING:  #694 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #694 (line in Coconut source)
        _field_defaults = {"enumDescription": __new__.__defaults__[0], "enumDirectives": __new__.__defaults__[1]}  #694 (line in Coconut source)

    def __renderGQL__(self) -> str:  #703 (line in Coconut source)
        return self.enumName + _directives(self.enumDirectives)  #703 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('enumName', 'enumDescription', 'enumDirectives'))  #703 (line in Coconut source)

class UnionMember(_coconut.NamedTuple("UnionMember", [("memberName", 'str'), ("nullary", 'bool')])):  #706 (line in Coconut source)
    """
    data UnionMember cat s = UnionMember {memberName :: TypeName, nullary :: Bool}
    """  #709 (line in Coconut source)

    __slots__ = ()  #706 (line in Coconut source)
    _coconut_is_data = True  #706 (line in Coconut source)
    __match_args__ = ('memberName', 'nullary')  #706 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #706 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #706 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #706 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #706 (line in Coconut source)
    def __eq__(self, other):  #706 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #706 (line in Coconut source)
    def __hash__(self):  #706 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #706 (line in Coconut source)
    if not TYPE_CHECKING:  #706 (line in Coconut source)
        memberName: str  #706 (line in Coconut source)
        nullary: bool  #706 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #706 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #706 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #706 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #706 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #706 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (memberName, nullary,) = _coconut.data_field_getters(2)  #706 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #706 (line in Coconut source)
    def __new__(cls, memberName: str, nullary: bool=False):  #706 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (memberName, nullary))  #706 (line in Coconut source)
    if not TYPE_CHECKING:  #706 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #706 (line in Coconut source)
        _field_defaults = {"nullary": __new__.__defaults__[0]}  #706 (line in Coconut source)

    @_coconut_tco  #711 (line in Coconut source)
    def nameCollision(self) -> GQLError:  #711 (line in Coconut source)
        return _coconut_tail_call_of(asError)(  #711 (line in Coconut source)
            "There can Be only one union variant named " + quoted(self.memberName))  #712 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('memberName', 'nullary'))  #711 (line in Coconut source)

if TYPE_CHECKING:  #716 (line in Coconut source)
    UnionTypeDefinition = _coconut.TypeAliasType("UnionTypeDefinition", 'T.Mapping[str, UnionMember]')  # type: _coconut.typing.TypeAlias  #716 (line in Coconut source)
else:  #716 (line in Coconut source)
    UnionTypeDefinition = _coconut_type_alias('UnionTypeDefinition', 'T.Mapping[str, UnionMember]', _coconut.globals())  #716 (line in Coconut source)



@_coconut_tco  #719 (line in Coconut source)
def toUnionMembers(xs: _coconut.typing.Iterable[UnionMember]) -> GQLResult[UnionTypeDefinition]:  #719 (line in Coconut source)
    return _coconut_tail_call_of(fromElems)(xs, ((lambda _coconut_obj: _coconut_obj.memberName) if TYPE_CHECKING else _coconut.operator.attrgetter("memberName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUnionMembers)  #719 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def mkInputUnionFields(members: UnionTypeDefinition) -> FieldsDefinition:  #723 (line in Coconut source)
    """
    mkInputUnionFields :: Foldable t => t (UnionMember IN s) -> FieldsDefinition IN s
    -- an input can only be one of an object's fields, all of which can be missing
    """  #727 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #728 (line in Coconut source)
        name: FieldDefinition(  #729 (line in Coconut source)
            name, TypeRef(unitTypeName if member.nullary else name, mkMaybeType))  #730 (line in Coconut source)
        for name, member in members.items()})  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkInputUnionFields)  #723 (line in Coconut source)


class _coconut_union_TypeContent(_coconut.union_base):  #736 (line in Coconut source)
    """
    data TypeContent a s
      = DataScalar {dataScalar :: ScalarDefinition}
      | DataEnum {enumMembers :: DataEnum s}
      | DataInputObject {inputObjectFields :: FieldsDefinition IN s}
      | DataInputUnion {inputUnionMembers :: UnionTypeDefinition IN s}
      | DataInterface {interfaceFields :: FieldsDefinition OUT s}
      | DataObject {objectImplements :: [TypeName], objectFields :: FieldsDefinition OUT s}
      | DataUnion {unionMembers :: UnionTypeDefinition OUT s}
    """  #746 (line in Coconut source)
    __slots__ = ()  #736 (line in Coconut source)
    if TYPE_CHECKING:  #736 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DataScalar], _coconut.typing.Type[DataEnum], _coconut.typing.Type[DataInputObject], _coconut.typing.Type[DataInputUnion], _coconut.typing.Type[DataInterface], _coconut.typing.Type[DataObject], _coconut.typing.Type[DataUnion]], ...]]'  #736 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TypeContent]]'  #736 (line in Coconut source)
    else:  #736 (line in Coconut source)
        _coconut_union_variants = ('DataScalar', 'DataEnum', 'DataInputObject', 'DataInputUnion', 'DataInterface', 'DataObject', 'DataUnion')  #736 (line in Coconut source)

    if TYPE_CHECKING:  #756 (line in Coconut source)
        def _order(self: TypeContent) -> int:  # pyright: ignore[reportGeneralTypeIssues]  #756 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #756 (line in Coconut source)
                if _coconut.isinstance(self, DataScalar) or _coconut.isinstance(self, DataEnum) or _coconut.isinstance(self, DataInputObject) or _coconut.isinstance(self, DataInputUnion) or _coconut.isinstance(self, DataInterface) or _coconut.isinstance(self, DataObject) or _coconut.isinstance(self, DataUnion):  #756 (line in Coconut source)
                    pass  #756 (line in Coconut source)
                else:  #756 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #756 (line in Coconut source)
            if _coconut.isinstance(self, DataScalar):  #758 (line in Coconut source)
                return 0  #758 (line in Coconut source)
            if _coconut.isinstance(self, DataEnum):  #759 (line in Coconut source)
                return 1  #759 (line in Coconut source)
            if _coconut.isinstance(self, DataInputObject):  #760 (line in Coconut source)
                return 2  #760 (line in Coconut source)
            if _coconut.isinstance(self, DataInputUnion):  #761 (line in Coconut source)
                return 3  #761 (line in Coconut source)
            if _coconut.isinstance(self, DataInterface):  #762 (line in Coconut source)
                return 4  #762 (line in Coconut source)
            if _coconut.isinstance(self, DataObject):  #763 (line in Coconut source)
                return 5  #763 (line in Coconut source)
            if _coconut.isinstance(self, DataUnion):  #764 (line in Coconut source)
                return 6  #764 (line in Coconut source)

            raise _coconut.NotImplementedError  #756 (line in Coconut source)
    else:  #756 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'int'}, classdict=_coconut.locals())  #756 (line in Coconut source)
        def _order(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #756 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #756 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #756 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #756 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #756 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #756 (line in Coconut source)
            if not _coconut_match_check_6:  #758 (line in Coconut source)
                if _coconut_match_args_len == 1:  #758 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[0]  #758 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_79, DataScalar):  #758 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is DataScalar and _coconut.len(_coconut_match_temp_79) == 1 else _coconut_match_data_fields(_coconut_match_temp_79, DataScalar, 'DataScalar', 1)  #758 (line in Coconut source)
                        if _coconut_match_temp_80 is not None:  #758 (line in Coconut source)
                            if not _coconut_match_kwargs:  #758 (line in Coconut source)
                                _coconut_match_check_6 = True  #758 (line in Coconut source)
                if _coconut_match_check_6:  #758 (line in Coconut source)

                    return 0  #758 (line in Coconut source)

            if not _coconut_match_check_6:  #759 (line in Coconut source)
                if _coconut_match_args_len == 1:  #759 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0]  #759 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_81, DataEnum):  #759 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_temp_81 if _coconut_type(_coconut_match_temp_81) is DataEnum and _coconut.len(_coconut_match_temp_81) == 1 else _coconut_match_data_fields(_coconut_match_temp_81, DataEnum, 'DataEnum', 1)  #759 (line in Coconut source)
                        if _coconut_match_temp_82 is not None:  #759 (line in Coconut source)
                            if not _coconut_match_kwargs:  #759 (line in Coconut source)
                                _coconut_match_check_6 = True  #759 (line in Coconut source)
                if _coconut_match_check_6:  #759 (line in Coconut source)

                    return 1  #759 (line in Coconut source)

            if not _coconut_match_check_6:  #760 (line in Coconut source)
                if _coconut_match_args_len == 1:  #760 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[0]  #760 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_83, DataInputObject):  #760 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_temp_83 if _coconut_type(_coconut_match_temp_83) is DataInputObject and _coconut.len(_coconut_match_temp_83) == 1 else _coconut_match_data_fields(_coconut_match_temp_83, DataInputObject, 'DataInputObject', 1)  #760 (line in Coconut source)
                        if _coconut_match_temp_84 is not None:  #760 (line in Coconut source)
                            if not _coconut_match_kwargs:  #760 (line in Coconut source)
                                _coconut_match_check_6 = True  #760 (line in Coconut source)
                if _coconut_match_check_6:  #760 (line in Coconut source)

                    return 2  #760 (line in Coconut source)

            if not _coconut_match_check_6:  #761 (line in Coconut source)
                if _coconut_match_args_len == 1:  #761 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[0]  #761 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_85, DataInputUnion):  #761 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_temp_85 if _coconut_type(_coconut_match_temp_85) is DataInputUnion and _coconut.len(_coconut_match_temp_85) == 1 else _coconut_match_data_fields(_coconut_match_temp_85, DataInputUnion, 'DataInputUnion', 1)  #761 (line in Coconut source)
                        if _coconut_match_temp_86 is not None:  #761 (line in Coconut source)
                            if not _coconut_match_kwargs:  #761 (line in Coconut source)
                                _coconut_match_check_6 = True  #761 (line in Coconut source)
                if _coconut_match_check_6:  #761 (line in Coconut source)

                    return 3  #761 (line in Coconut source)

            if not _coconut_match_check_6:  #762 (line in Coconut source)
                if _coconut_match_args_len == 1:  #762 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[0]  #762 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_87, DataInterface):  #762 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_match_temp_87 if _coconut_type(_coconut_match_temp_87) is DataInterface and _coconut.len(_coconut_match_temp_87) == 1 else _coconut_match_data_fields(_coconut_match_temp_87, DataInterface, 'DataInterface', 1)  #762 (line in Coconut source)
                        if _coconut_match_temp_88 is not None:  #762 (line in Coconut source)
                            if not _coconut_match_kwargs:  #762 (line in Coconut source)
                                _coconut_match_check_6 = True  #762 (line in Coconut source)
                if _coconut_match_check_6:  #762 (line in Coconut source)

                    return 4  #762 (line in Coconut source)

            if not _coconut_match_check_6:  #763 (line in Coconut source)
                if _coconut_match_args_len == 1:  #763 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[0]  #763 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_89, DataObject):  #763 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_89 if _coconut_type(_coconut_match_temp_89) is DataObject and _coconut.len(_coconut_match_temp_89) == 2 else _coconut_match_data_fields(_coconut_match_temp_89, DataObject, 'DataObject', 2)  #763 (line in Coconut source)
                        if _coconut_match_temp_90 is not None:  #763 (line in Coconut source)
                            if not _coconut_match_kwargs:  #763 (line in Coconut source)
                                _coconut_match_check_6 = True  #763 (line in Coconut source)
                if _coconut_match_check_6:  #763 (line in Coconut source)

                    return 5  #763 (line in Coconut source)

            if not _coconut_match_check_6:  #764 (line in Coconut source)
                if _coconut_match_args_len == 1:  #764 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[0]  #764 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_91, DataUnion):  #764 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut_match_temp_91 if _coconut_type(_coconut_match_temp_91) is DataUnion and _coconut.len(_coconut_match_temp_91) == 1 else _coconut_match_data_fields(_coconut_match_temp_91, DataUnion, 'DataUnion', 1)  #764 (line in Coconut source)
                        if _coconut_match_temp_92 is not None:  #764 (line in Coconut source)
                            if not _coconut_match_kwargs:  #764 (line in Coconut source)
                                _coconut_match_check_6 = True  #764 (line in Coconut source)
                if _coconut_match_check_6:  #764 (line in Coconut source)

                    return 6  #764 (line in Coconut source)


            if _coconut_match_check_6 is False:  #756 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _order', _coconut_match_args, _coconut_match_kwargs)  #756 (line in Coconut source)




    if TYPE_CHECKING:  #766 (line in Coconut source)
        def _declaration(self: TypeContent, name: str) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #766 (line in Coconut source)
            """What's written for a type with this name (and directives)."""  #766 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #766 (line in Coconut source)
                if _coconut.isinstance(self, DataScalar) or _coconut.isinstance(self, DataEnum) or _coconut.isinstance(self, DataInputObject) or _coconut.isinstance(self, DataInputUnion) or _coconut.isinstance(self, DataInterface) or _coconut.isinstance(self, DataObject) or _coconut.isinstance(self, DataUnion):  #766 (line in Coconut source)
                    pass  #766 (line in Coconut source)
                else:  #766 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #766 (line in Coconut source)
            if _coconut.isinstance(self, DataScalar):  #769 (line in Coconut source)
                return "scalar " + name  #769 (line in Coconut source)
            if _coconut.isinstance(self, DataEnum):  #770 (line in Coconut source)
                tags = self.enumMembers  #770 (line in Coconut source)
                return "enum " + name + _block(map(render, tags))  #770 (line in Coconut source)
            if _coconut.isinstance(self, DataInputObject):  #771 (line in Coconut source)
                _coconut_case_fields_10 = self.inputObjectFields  #771 (line in Coconut source)
                return "input " + name + _fields(_coconut_case_fields_10)  #771 (line in Coconut source)
            if _coconut.isinstance(self, DataInputUnion):  #772 (line in Coconut source)
                _coconut_case_members_0 = self.inputUnionMembers  #772 (line in Coconut source)
                return "input " + name + _fields(mkInputUnionFields(_coconut_case_members_0))  #773 (line in Coconut source)
            if _coconut.isinstance(self, DataInterface):  #774 (line in Coconut source)
                _coconut_case_fields_11 = self.interfaceFields  #774 (line in Coconut source)
                return "interface " + name + _fields(_coconut_case_fields_11)  #774 (line in Coconut source)
            if _coconut.isinstance(self, DataObject):  #775 (line in Coconut source)
                _coconut_case_fields_12 = self.objectFields  #775 (line in Coconut source)
                return "type " + name + _fields(_coconut_case_fields_12)  #775 (line in Coconut source)
            if _coconut.isinstance(self, DataUnion):  #776 (line in Coconut source)
                _coconut_case_members_1 = self.unionMembers  #777 (line in Coconut source)
                return ("union " + name + " = " + " | ".join(_coconut_case_members_1))  #777 (line in Coconut source)


            raise _coconut.NotImplementedError  #766 (line in Coconut source)
    else:  #766 (line in Coconut source)
        @_coconut_match_params('1 self, name', {"name": 'str', "return": 'str'}, classdict=_coconut.locals())  #766 (line in Coconut source)
        def _declaration(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #766 (line in Coconut source)
            """What's written for a type with this name (and directives)."""  #766 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #766 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #766 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #766 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #766 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #766 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #766 (line in Coconut source)
            if not _coconut_match_check_7:  #769 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #769 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #769 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[0]  #769 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #769 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_93, DataScalar):  #769 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_match_temp_93 if _coconut_type(_coconut_match_temp_93) is DataScalar and _coconut.len(_coconut_match_temp_93) == 1 else _coconut_match_data_fields(_coconut_match_temp_93, DataScalar, 'DataScalar', 1)  #769 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_94  #769 (line in Coconut source)
                        if _coconut_match_temp_95 is not None:  #769 (line in Coconut source)
                            if not _coconut_match_kwargs:  #769 (line in Coconut source)
                                _coconut_match_check_7 = True  #769 (line in Coconut source)
                if _coconut_match_check_7:  #769 (line in Coconut source)
                    name = _coconut_match_set_name_name  #769 (line in Coconut source)

                    return "scalar " + name  #769 (line in Coconut source)

            if not _coconut_match_check_7:  #770 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #770 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #770 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[0]  #770 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #770 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_96, DataEnum):  #770 (line in Coconut source)
                        _coconut_match_temp_98 = _coconut_match_temp_96 if _coconut_type(_coconut_match_temp_96) is DataEnum and _coconut.len(_coconut_match_temp_96) == 1 else _coconut_match_data_fields(_coconut_match_temp_96, DataEnum, 'DataEnum', 1)  #770 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_97  #770 (line in Coconut source)
                        if _coconut_match_temp_98 is not None:  #770 (line in Coconut source)
                            _coconut_match_set_name_tags = _coconut_match_temp_98[0]  #770 (line in Coconut source)
                            if not _coconut_match_kwargs:  #770 (line in Coconut source)
                                _coconut_match_check_7 = True  #770 (line in Coconut source)
                if _coconut_match_check_7:  #770 (line in Coconut source)
                    tags = _coconut_match_set_name_tags  #770 (line in Coconut source)
                    name = _coconut_match_set_name_name  #770 (line in Coconut source)

                    return "enum " + name + _block(map(render, tags))  #770 (line in Coconut source)

            if not _coconut_match_check_7:  #771 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #771 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #771 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[0]  #771 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #771 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_99, DataInputObject):  #771 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_match_temp_99 if _coconut_type(_coconut_match_temp_99) is DataInputObject and _coconut.len(_coconut_match_temp_99) == 1 else _coconut_match_data_fields(_coconut_match_temp_99, DataInputObject, 'DataInputObject', 1)  #771 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_100  #771 (line in Coconut source)
                        if _coconut_match_temp_101 is not None:  #771 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_101[0]  #771 (line in Coconut source)
                            if not _coconut_match_kwargs:  #771 (line in Coconut source)
                                _coconut_match_check_7 = True  #771 (line in Coconut source)
                if _coconut_match_check_7:  #771 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #771 (line in Coconut source)
                    name = _coconut_match_set_name_name  #771 (line in Coconut source)

                    return "input " + name + _fields(fields)  #771 (line in Coconut source)

            if not _coconut_match_check_7:  #772 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #772 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #772 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[0]  #772 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #772 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_102, DataInputUnion):  #772 (line in Coconut source)
                        _coconut_match_temp_104 = _coconut_match_temp_102 if _coconut_type(_coconut_match_temp_102) is DataInputUnion and _coconut.len(_coconut_match_temp_102) == 1 else _coconut_match_data_fields(_coconut_match_temp_102, DataInputUnion, 'DataInputUnion', 1)  #772 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_103  #772 (line in Coconut source)
                        if _coconut_match_temp_104 is not None:  #772 (line in Coconut source)
                            _coconut_match_set_name_members = _coconut_match_temp_104[0]  #772 (line in Coconut source)
                            if not _coconut_match_kwargs:  #772 (line in Coconut source)
                                _coconut_match_check_7 = True  #772 (line in Coconut source)
                if _coconut_match_check_7:  #772 (line in Coconut source)
                    members = _coconut_match_set_name_members  #772 (line in Coconut source)
                    name = _coconut_match_set_name_name  #772 (line in Coconut source)

                    return "input " + name + _fields(mkInputUnionFields(members))  #773 (line in Coconut source)

            if not _coconut_match_check_7:  #774 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #774 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #774 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[0]  #774 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #774 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_105, DataInterface):  #774 (line in Coconut source)
                        _coconut_match_temp_107 = _coconut_match_temp_105 if _coconut_type(_coconut_match_temp_105) is DataInterface and _coconut.len(_coconut_match_temp_105) == 1 else _coconut_match_data_fields(_coconut_match_temp_105, DataInterface, 'DataInterface', 1)  #774 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_106  #774 (line in Coconut source)
                        if _coconut_match_temp_107 is not None:  #774 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_107[0]  #774 (line in Coconut source)
                            if not _coconut_match_kwargs:  #774 (line in Coconut source)
                                _coconut_match_check_7 = True  #774 (line in Coconut source)
                if _coconut_match_check_7:  #774 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #774 (line in Coconut source)
                    name = _coconut_match_set_name_name  #774 (line in Coconut source)

                    return "interface " + name + _fields(fields)  #774 (line in Coconut source)

            if not _coconut_match_check_7:  #775 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #775 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #775 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[0]  #775 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #775 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_108, DataObject):  #775 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_match_temp_108 if _coconut_type(_coconut_match_temp_108) is DataObject and _coconut.len(_coconut_match_temp_108) == 2 else _coconut_match_data_fields(_coconut_match_temp_108, DataObject, 'DataObject', 2)  #775 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_109  #775 (line in Coconut source)
                        if _coconut_match_temp_110 is not None:  #775 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_110[1]  #775 (line in Coconut source)
                            if not _coconut_match_kwargs:  #775 (line in Coconut source)
                                _coconut_match_check_7 = True  #775 (line in Coconut source)
                if _coconut_match_check_7:  #775 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #775 (line in Coconut source)
                    name = _coconut_match_set_name_name  #775 (line in Coconut source)

                    return "type " + name + _fields(fields)  #775 (line in Coconut source)

            if not _coconut_match_check_7:  #776 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #776 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)):  #776 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[0]  #776 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #776 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_111, DataUnion):  #776 (line in Coconut source)
                        _coconut_match_temp_113 = _coconut_match_temp_111 if _coconut_type(_coconut_match_temp_111) is DataUnion and _coconut.len(_coconut_match_temp_111) == 1 else _coconut_match_data_fields(_coconut_match_temp_111, DataUnion, 'DataUnion', 1)  #776 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_112  #776 (line in Coconut source)
                        if _coconut_match_temp_113 is not None:  #776 (line in Coconut source)
                            _coconut_match_set_name_members = _coconut_match_temp_113[0]  #776 (line in Coconut source)
                            if not _coconut_match_kwargs:  #776 (line in Coconut source)
                                _coconut_match_check_7 = True  #776 (line in Coconut source)
                if _coconut_match_check_7:  #776 (line in Coconut source)
                    members = _coconut_match_set_name_members  #776 (line in Coconut source)
                    name = _coconut_match_set_name_name  #776 (line in Coconut source)

                    return ("union " + name + " = " + " | ".join(members))  #777 (line in Coconut source)



            if _coconut_match_check_7 is False:  #766 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _declaration', _coconut_match_args, _coconut_match_kwargs)  #766 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #736 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TypeContent = _coconut.class_named(_coconut_py_str('TypeContent'))(_coconut_union_TypeContent)  #736 (line in Coconut source)
class DataScalar(_coconut_union_TypeContent, _coconut.NamedTuple("DataScalar", [("dataScalar", 'ScalarDefinition')]), _coconut.union_variant):  #747 (line in Coconut source)
    __slots__ = ()  #747 (line in Coconut source)
    _coconut_is_data = True  #747 (line in Coconut source)
    __match_args__ = ('dataScalar',)  #747 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #747 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #747 (line in Coconut source)
    def __eq__(self, other):  #747 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #747 (line in Coconut source)
    def __hash__(self):  #747 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #747 (line in Coconut source)
    if not TYPE_CHECKING:  #747 (line in Coconut source)
        dataScalar: ScalarDefinition  #747 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #747 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #747 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #747 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #747 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #747 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dataScalar,) = _coconut.data_field_getters(1)  #747 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #747 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dataScalar',))  #747 (line in Coconut source)
class DataEnum(_coconut_union_TypeContent, _coconut.NamedTuple("DataEnum", [("enumMembers", '_coconut.typing.Sequence[EnumValue]')]), _coconut.union_variant):  #748 (line in Coconut source)
    __slots__ = ()  #748 (line in Coconut source)
    _coconut_is_data = True  #748 (line in Coconut source)
    __match_args__ = ('enumMembers',)  #748 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #748 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #748 (line in Coconut source)
    def __eq__(self, other):  #748 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #748 (line in Coconut source)
    def __hash__(self):  #748 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #748 (line in Coconut source)
    if not TYPE_CHECKING:  #748 (line in Coconut source)
        enumMembers: _coconut.typing.Sequence[EnumValue]  #748 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #748 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #748 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #748 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #748 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #748 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (enumMembers,) = _coconut.data_field_getters(1)  #748 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #748 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('enumMembers',))  #748 (line in Coconut source)
class DataInputObject(_coconut_union_TypeContent, _coconut.NamedTuple("DataInputObject", [("inputObjectFields", 'FieldsDefinition')]), _coconut.union_variant):  #749 (line in Coconut source)
    __slots__ = ()  #749 (line in Coconut source)
    _coconut_is_data = True  #749 (line in Coconut source)
    __match_args__ = ('inputObjectFields',)  #749 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #749 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #749 (line in Coconut source)
    def __eq__(self, other):  #749 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #749 (line in Coconut source)
    def __hash__(self):  #749 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #749 (line in Coconut source)
    if not TYPE_CHECKING:  #749 (line in Coconut source)
        inputObjectFields: FieldsDefinition  #749 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #749 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #749 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #749 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #749 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #749 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputObjectFields,) = _coconut.data_field_getters(1)  #749 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #749 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputObjectFields',))  #749 (line in Coconut source)
class DataInputUnion(_coconut_union_TypeContent, _coconut.NamedTuple("DataInputUnion", [("inputUnionMembers", 'UnionTypeDefinition')]), _coconut.union_variant):  #750 (line in Coconut source)
    __slots__ = ()  #750 (line in Coconut source)
    _coconut_is_data = True  #750 (line in Coconut source)
    __match_args__ = ('inputUnionMembers',)  #750 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #750 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #750 (line in Coconut source)
    def __eq__(self, other):  #750 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #750 (line in Coconut source)
    def __hash__(self):  #750 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #750 (line in Coconut source)
    if not TYPE_CHECKING:  #750 (line in Coconut source)
        inputUnionMembers: UnionTypeDefinition  #750 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #750 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #750 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #750 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #750 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #750 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inputUnionMembers,) = _coconut.data_field_getters(1)  #750 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #750 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inputUnionMembers',))  #750 (line in Coconut source)
class DataInterface(_coconut_union_TypeContent, _coconut.NamedTuple("DataInterface", [("interfaceFields", 'FieldsDefinition')]), _coconut.union_variant):  #751 (line in Coconut source)
    __slots__ = ()  #751 (line in Coconut source)
    _coconut_is_data = True  #751 (line in Coconut source)
    __match_args__ = ('interfaceFields',)  #751 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #751 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #751 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #751 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #751 (line in Coconut source)
    def __eq__(self, other):  #751 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #751 (line in Coconut source)
    def __hash__(self):  #751 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #751 (line in Coconut source)
    if not TYPE_CHECKING:  #751 (line in Coconut source)
        interfaceFields: FieldsDefinition  #751 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #751 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #751 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #751 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #751 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #751 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interfaceFields,) = _coconut.data_field_getters(1)  #751 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #751 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interfaceFields',))  #751 (line in Coconut source)
class DataObject(_coconut_union_TypeContent, _coconut.NamedTuple("DataObject", [("objectImplements", '_coconut.typing.Sequence[str]'), ("objectFields", 'FieldsDefinition')]), _coconut.union_variant):  #752 (line in Coconut source)
    __slots__ = ()  #752 (line in Coconut source)
    _coconut_is_data = True  #752 (line in Coconut source)
    __match_args__ = ('objectImplements', 'objectFields')  #752 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #752 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #752 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #752 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #752 (line in Coconut source)
    def __eq__(self, other):  #752 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #752 (line in Coconut source)
    def __hash__(self):  #752 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #752 (line in Coconut source)
    if not TYPE_CHECKING:  #752 (line in Coconut source)
        objectImplements: _coconut.typing.Sequence[str]  #752 (line in Coconut source)
        objectFields: FieldsDefinition  #752 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #752 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #752 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #752 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #752 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #752 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (objectImplements, objectFields,) = _coconut.data_field_getters(2)  #752 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #752 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('objectImplements', 'objectFields'))  #752 (line in Coconut source)
class DataUnion(_coconut_union_TypeContent, _coconut.NamedTuple("DataUnion", [("unionMembers", 'UnionTypeDefinition')]), _coconut.union_variant):  #753 (line in Coconut source)
    __slots__ = ()  #753 (line in Coconut source)
    _coconut_is_data = True  #753 (line in Coconut source)
    __match_args__ = ('unionMembers',)  #753 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #753 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #753 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #753 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #753 (line in Coconut source)
    def __eq__(self, other):  #753 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #753 (line in Coconut source)
    def __hash__(self):  #753 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #753 (line in Coconut source)
    if not TYPE_CHECKING:  #753 (line in Coconut source)
        unionMembers: UnionTypeDefinition  #753 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #753 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #753 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #753 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #753 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #753 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unionMembers,) = _coconut.data_field_getters(1)  #753 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #753 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unionMembers',))  #753 (line in Coconut source)

if TYPE_CHECKING:  #736 (line in Coconut source)
    TypeContent: _coconut.typing.TypeAlias = DataScalar | DataEnum | DataInputObject | DataInputUnion | DataInterface | DataObject | DataUnion  #736 (line in Coconut source)
else:  #736 (line in Coconut source)
    _coconut_union_TypeContent.__union_variants__ = (DataScalar, DataEnum, DataInputObject, DataInputUnion, DataInterface, DataObject, DataUnion)  #736 (line in Coconut source)
    _coconut_union_TypeContent.__union__ = _coconut_union_TypeContent  #736 (line in Coconut source)
    TypeContent = _coconut_union_TypeContent  #736 (line in Coconut source)

def isLeaf(content: TypeContent) -> bool:  #781 (line in Coconut source)
    """
    isLeaf :: TypeContent TRUE a s -> Bool
    """  #784 (line in Coconut source)
    return (_coconut.isinstance)(content, (DataScalar, DataEnum))  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isLeaf)  #781 (line in Coconut source)


def isInputType(content: TypeContent) -> bool:  #788 (line in Coconut source)
    """Whether it can be the type of an argument."""  #789 (line in Coconut source)
    return (_coconut.isinstance)(content, (DataScalar, DataEnum, DataInputObject, DataInputUnion))  #790 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInputType)  #788 (line in Coconut source)


def isOutputType(content: TypeContent) -> bool:  #793 (line in Coconut source)
    """Whether it can be the type of a result."""  #794 (line in Coconut source)
    return not (_coconut.isinstance)(content, (DataInputObject, DataInputUnion))  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOutputType)  #793 (line in Coconut source)


if TYPE_CHECKING:  #798 (line in Coconut source)
    def kindOf(content: TypeContent) -> str:  #798 (line in Coconut source)
        """
    kindOf :: TypeDefinition a s -> TypeKind
    -- which is a str here
    """  #798 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #798 (line in Coconut source)
            if _coconut.isinstance(content, DataScalar) or _coconut.isinstance(content, DataEnum) or _coconut.isinstance(content, DataInputObject) or _coconut.isinstance(content, DataInputUnion) or _coconut.isinstance(content, DataInterface) or _coconut.isinstance(content, DataObject) or _coconut.isinstance(content, DataUnion):  #798 (line in Coconut source)
                pass  #798 (line in Coconut source)
            else:  #798 (line in Coconut source)
                _coconut.match_must_be_total(content)  #798 (line in Coconut source)
        if _coconut.isinstance(content, DataScalar):  #804 (line in Coconut source)
            return "SCALAR"  #804 (line in Coconut source)
        if _coconut.isinstance(content, DataEnum):  #805 (line in Coconut source)
            return "ENUM"  #805 (line in Coconut source)
        if _coconut.isinstance(content, DataInputObject):  #806 (line in Coconut source)
            return "INPUT_OBJECT"  #806 (line in Coconut source)
        if _coconut.isinstance(content, DataInputUnion):  #807 (line in Coconut source)
            return "INPUT_OBJECT"  #807 (line in Coconut source)
        if _coconut.isinstance(content, DataInterface):  #808 (line in Coconut source)
            return "INTERFACE"  #808 (line in Coconut source)
        if _coconut.isinstance(content, DataObject):  #809 (line in Coconut source)
            return "OBJECT"  #809 (line in Coconut source)
        if _coconut.isinstance(content, DataUnion):  #810 (line in Coconut source)
            return "UNION"  #810 (line in Coconut source)


        raise _coconut.NotImplementedError  #798 (line in Coconut source)
else:  #798 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'TypeContent', "return": 'str'})  #798 (line in Coconut source)
    def kindOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #798 (line in Coconut source)
        """
    kindOf :: TypeDefinition a s -> TypeKind
    -- which is a str here
    """  #798 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #798 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #798 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #798 (line in Coconut source)
        if not _coconut_match_check_8:  #804 (line in Coconut source)
            if _coconut_match_args_len == 1:  #804 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[0]  #804 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_114, DataScalar):  #804 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_temp_114 if _coconut_type(_coconut_match_temp_114) is DataScalar and _coconut.len(_coconut_match_temp_114) == 1 else _coconut_match_data_fields(_coconut_match_temp_114, DataScalar, 'DataScalar', 1)  #804 (line in Coconut source)
                    if _coconut_match_temp_115 is not None:  #804 (line in Coconut source)
                        if not _coconut_match_kwargs:  #804 (line in Coconut source)
                            _coconut_match_check_8 = True  #804 (line in Coconut source)
            if _coconut_match_check_8:  #804 (line in Coconut source)

                return "SCALAR"  #804 (line in Coconut source)

        if not _coconut_match_check_8:  #805 (line in Coconut source)
            if _coconut_match_args_len == 1:  #805 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[0]  #805 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_116, DataEnum):  #805 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_temp_116 if _coconut_type(_coconut_match_temp_116) is DataEnum and _coconut.len(_coconut_match_temp_116) == 1 else _coconut_match_data_fields(_coconut_match_temp_116, DataEnum, 'DataEnum', 1)  #805 (line in Coconut source)
                    if _coconut_match_temp_117 is not None:  #805 (line in Coconut source)
                        if not _coconut_match_kwargs:  #805 (line in Coconut source)
                            _coconut_match_check_8 = True  #805 (line in Coconut source)
            if _coconut_match_check_8:  #805 (line in Coconut source)

                return "ENUM"  #805 (line in Coconut source)

        if not _coconut_match_check_8:  #806 (line in Coconut source)
            if _coconut_match_args_len == 1:  #806 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[0]  #806 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_118, DataInputObject):  #806 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_temp_118 if _coconut_type(_coconut_match_temp_118) is DataInputObject and _coconut.len(_coconut_match_temp_118) == 1 else _coconut_match_data_fields(_coconut_match_temp_118, DataInputObject, 'DataInputObject', 1)  #806 (line in Coconut source)
                    if _coconut_match_temp_119 is not None:  #806 (line in Coconut source)
                        if not _coconut_match_kwargs:  #806 (line in Coconut source)
                            _coconut_match_check_8 = True  #806 (line in Coconut source)
            if _coconut_match_check_8:  #806 (line in Coconut source)

                return "INPUT_OBJECT"  #806 (line in Coconut source)

        if not _coconut_match_check_8:  #807 (line in Coconut source)
            if _coconut_match_args_len == 1:  #807 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[0]  #807 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_120, DataInputUnion):  #807 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_temp_120 if _coconut_type(_coconut_match_temp_120) is DataInputUnion and _coconut.len(_coconut_match_temp_120) == 1 else _coconut_match_data_fields(_coconut_match_temp_120, DataInputUnion, 'DataInputUnion', 1)  #807 (line in Coconut source)
                    if _coconut_match_temp_121 is not None:  #807 (line in Coconut source)
                        if not _coconut_match_kwargs:  #807 (line in Coconut source)
                            _coconut_match_check_8 = True  #807 (line in Coconut source)
            if _coconut_match_check_8:  #807 (line in Coconut source)

                return "INPUT_OBJECT"  #807 (line in Coconut source)

        if not _coconut_match_check_8:  #808 (line in Coconut source)
            if _coconut_match_args_len == 1:  #808 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0]  #808 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_122, DataInterface):  #808 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_temp_122 if _coconut_type(_coconut_match_temp_122) is DataInterface and _coconut.len(_coconut_match_temp_122) == 1 else _coconut_match_data_fields(_coconut_match_temp_122, DataInterface, 'DataInterface', 1)  #808 (line in Coconut source)
                    if _coconut_match_temp_123 is not None:  #808 (line in Coconut source)
                        if not _coconut_match_kwargs:  #808 (line in Coconut source)
                            _coconut_match_check_8 = True  #808 (line in Coconut source)
            if _coconut_match_check_8:  #808 (line in Coconut source)

                return "INTERFACE"  #808 (line in Coconut source)

        if not _coconut_match_check_8:  #809 (line in Coconut source)
            if _coconut_match_args_len == 1:  #809 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0]  #809 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_124, DataObject):  #809 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_temp_124 if _coconut_type(_coconut_match_temp_124) is DataObject and _coconut.len(_coconut_match_temp_124) == 2 else _coconut_match_data_fields(_coconut_match_temp_124, DataObject, 'DataObject', 2)  #809 (line in Coconut source)
                    if _coconut_match_temp_125 is not None:  #809 (line in Coconut source)
                        if not _coconut_match_kwargs:  #809 (line in Coconut source)
                            _coconut_match_check_8 = True  #809 (line in Coconut source)
            if _coconut_match_check_8:  #809 (line in Coconut source)

                return "OBJECT"  #809 (line in Coconut source)

        if not _coconut_match_check_8:  #810 (line in Coconut source)
            if _coconut_match_args_len == 1:  #810 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0]  #810 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_126, DataUnion):  #810 (line in Coconut source)
                    _coconut_match_temp_127 = _coconut_match_temp_126 if _coconut_type(_coconut_match_temp_126) is DataUnion and _coconut.len(_coconut_match_temp_126) == 1 else _coconut_match_data_fields(_coconut_match_temp_126, DataUnion, 'DataUnion', 1)  #810 (line in Coconut source)
                    if _coconut_match_temp_127 is not None:  #810 (line in Coconut source)
                        if not _coconut_match_kwargs:  #810 (line in Coconut source)
                            _coconut_match_check_8 = True  #810 (line in Coconut source)
            if _coconut_match_check_8:  #810 (line in Coconut source)

                return "UNION"  #810 (line in Coconut source)



        if _coconut_match_check_8 is False:  #798 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def kindOf', _coconut_match_args, _coconut_match_kwargs)  #798 (line in Coconut source)




class TypeDefinition(_coconut.NamedTuple("TypeDefinition", [("typeName", 'str'), ("typeContent", 'TypeContent'), ("typeDescription", 'Maybe[str]'), ("typeDirectives", 'Directives')])):  #813 (line in Coconut source)
    """
    data TypeDefinition a s = TypeDefinition
      { typeName :: TypeName, typeContent :: TypeContent TRUE a s,
        typeDescription :: Maybe Description, typeDirectives :: Directives s }
    """  #823 (line in Coconut source)

    __slots__ = ()  #813 (line in Coconut source)
    _coconut_is_data = True  #813 (line in Coconut source)
    __match_args__ = ('typeName', 'typeContent', 'typeDescription', 'typeDirectives')  #813 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #813 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #813 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #813 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #813 (line in Coconut source)
    def __eq__(self, other):  #813 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #813 (line in Coconut source)
    def __hash__(self):  #813 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #813 (line in Coconut source)
    if not TYPE_CHECKING:  #813 (line in Coconut source)
        typeName: str  #813 (line in Coconut source)
        typeContent: TypeContent  #813 (line in Coconut source)
        typeDescription: Maybe[str]  #813 (line in Coconut source)
        typeDirectives: Directives  #813 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #813 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #813 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #813 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #813 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #813 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (typeName, typeContent, typeDescription, typeDirectives,) = _coconut.data_field_getters(4)  #813 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #813 (line in Coconut source)
    def __new__(cls,  #813 (line in Coconut source)
        typeName: str,  #814 (line in Coconut source)
        typeContent: TypeContent,  #815 (line in Coconut source)
        typeDescription: Maybe[str]=nothing,  #816 (line in Coconut source)
        typeDirectives: Directives=frozendict()):  #817 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (typeName, typeContent, typeDescription, typeDirectives))  #813 (line in Coconut source)
    if not TYPE_CHECKING:  #813 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #813 (line in Coconut source)
        _field_defaults = {"typeDescription": __new__.__defaults__[0], "typeDirectives": __new__.__defaults__[1]}  #813 (line in Coconut source)

    def __renderGQL__(self) -> str:  #825 (line in Coconut source)
        return (self.typeContent._declaration(  #826 (line in Coconut source)
                self.typeName + _directives(self.typeDirectives))  #827 (line in Coconut source)
            + "\n")  #829 (line in Coconut source)


    @_coconut_tco  #832 (line in Coconut source)
    def nameCollision(self) -> GQLError:  #832 (line in Coconut source)
        return _coconut_tail_call_of(asError)(  #832 (line in Coconut source)
            f"There can Be only One TypeDefinition Named {quoted(self.typeName)}.")  #833 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('typeName', 'typeContent', 'typeDescription', 'typeDirectives'))  #832 (line in Coconut source)

def mkScalar(name: str) -> TypeDefinition:  #837 (line in Coconut source)
    """
    createScalarType :: TypeName -> TypeDefinition a s
    -- which anything is a value of
    """  #841 (line in Coconut source)
    return TypeDefinition(name, DataScalar(ScalarDefinition(Just)))  #842 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkScalar)  #837 (line in Coconut source)


if TYPE_CHECKING:  #845 (line in Coconut source)
    TypeDefinitions = _coconut.TypeAliasType("TypeDefinitions", 'T.Mapping[str, TypeDefinition]')  # type: _coconut.typing.TypeAlias  #845 (line in Coconut source)
else:  #845 (line in Coconut source)
    TypeDefinitions = _coconut_type_alias('TypeDefinitions', 'T.Mapping[str, TypeDefinition]', _coconut.globals())  #845 (line in Coconut source)



@_coconut_tco  #848 (line in Coconut source)
def toTypeDefinitions(xs: _coconut.typing.Iterable[TypeDefinition]) -> GQLResult[TypeDefinitions]:  #848 (line in Coconut source)
    return _coconut_tail_call_of(fromElems)(xs, ((lambda _coconut_obj: _coconut_obj.typeName) if TYPE_CHECKING else _coconut.operator.attrgetter("typeName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))  #849 (line in Coconut source)


# Schemas:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTypeDefinitions)  #848 (line in Coconut source)


class RootOperation(_coconut.NamedTuple("RootOperation", [("rootOperationType", 'OperationType'), ("rootOperationTypeDefinitionName", 'str')])):  #855 (line in Coconut source)
    """
    data RootOperationTypeDefinition = RootOperationTypeDefinition
      {rootOperationType :: OperationType, rootOperationTypeDefinitionName :: TypeName}
    """  #862 (line in Coconut source)

    __slots__ = ()  #855 (line in Coconut source)
    _coconut_is_data = True  #855 (line in Coconut source)
    __match_args__ = ('rootOperationType', 'rootOperationTypeDefinitionName')  #855 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #855 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #855 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #855 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #855 (line in Coconut source)
    def __eq__(self, other):  #855 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #855 (line in Coconut source)
    def __hash__(self):  #855 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #855 (line in Coconut source)
    if not TYPE_CHECKING:  #855 (line in Coconut source)
        rootOperationType: OperationType  #855 (line in Coconut source)
        rootOperationTypeDefinitionName: str  #855 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #855 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #855 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #855 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #855 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #855 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rootOperationType, rootOperationTypeDefinitionName,) = _coconut.data_field_getters(2)  #855 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #855 (line in Coconut source)

    def __renderGQL__(self) -> str:  #864 (line in Coconut source)
        return f"{self.rootOperationType}: {self.rootOperationTypeDefinitionName}"  #865 (line in Coconut source)


    @_coconut_tco  #867 (line in Coconut source)
    def nameCollision(self) -> GQLError:  #867 (line in Coconut source)
        return _coconut_tail_call_of(asError)(  #867 (line in Coconut source)
            "There can Be only One TypeDefinition for schema."  #868 (line in Coconut source)
            + quoted(self.rootOperationType))  #869 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rootOperationType', 'rootOperationTypeDefinitionName'))  #867 (line in Coconut source)

class SchemaDefinition(_coconut.NamedTuple("SchemaDefinition", [("schemaDirectives", 'Directives'), ("unSchemaDefinition", 'T.Mapping[OperationType, RootOperation]')])):  #873 (line in Coconut source)
    """
    data SchemaDefinition = SchemaDefinition
      { schemaDirectives :: Directives CONST,
        unSchemaDefinition :: OrdMap OperationType RootOperationTypeDefinition }
    """  #881 (line in Coconut source)


    __slots__ = ()  #873 (line in Coconut source)
    _coconut_is_data = True  #873 (line in Coconut source)
    __match_args__ = ('schemaDirectives', 'unSchemaDefinition')  #873 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #873 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #873 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #873 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #873 (line in Coconut source)
    def __eq__(self, other):  #873 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #873 (line in Coconut source)
    def __hash__(self):  #873 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #873 (line in Coconut source)
    if not TYPE_CHECKING:  #873 (line in Coconut source)
        schemaDirectives: Directives  #873 (line in Coconut source)
        unSchemaDefinition: T.Mapping[OperationType, RootOperation]  #873 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #873 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #873 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #873 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #873 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #873 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (schemaDirectives, unSchemaDefinition,) = _coconut.data_field_getters(2)  #873 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #873 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('schemaDirectives', 'unSchemaDefinition'))  #873 (line in Coconut source)

class _coconut_union_RawTypeDefinition(_coconut.union_base):  #884 (line in Coconut source)
    """
    data RawTypeDefinition
      = RawSchemaDefinition SchemaDefinition
      | RawTypeDefinition (TypeDefinition ANY CONST)
      | RawDirectiveDefinition (DirectiveDefinition CONST)
    -- a part of a document with a schema
    """  #891 (line in Coconut source)
    __slots__ = ()  #884 (line in Coconut source)
    if TYPE_CHECKING:  #884 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RawSchemaDefinition], _coconut.typing.Type[RawType], _coconut.typing.Type[RawDirectiveDefinition]], ...]]'  #884 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RawTypeDefinition]]'  #884 (line in Coconut source)
    else:  #884 (line in Coconut source)
        _coconut_union_variants = ('RawSchemaDefinition', 'RawType', 'RawDirectiveDefinition')  #884 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RawTypeDefinition = _coconut.class_named(_coconut_py_str('RawTypeDefinition'))(_coconut_union_RawTypeDefinition)  #884 (line in Coconut source)
class RawSchemaDefinition(_coconut_union_RawTypeDefinition, _coconut.NamedTuple("RawSchemaDefinition", [("schemaDefinition", 'SchemaDefinition')]), _coconut.union_variant):  #892 (line in Coconut source)
    __slots__ = ()  #892 (line in Coconut source)
    _coconut_is_data = True  #892 (line in Coconut source)
    __match_args__ = ('schemaDefinition',)  #892 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #892 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #892 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #892 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #892 (line in Coconut source)
    def __eq__(self, other):  #892 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #892 (line in Coconut source)
    def __hash__(self):  #892 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #892 (line in Coconut source)
    if not TYPE_CHECKING:  #892 (line in Coconut source)
        schemaDefinition: SchemaDefinition  #892 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #892 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #892 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #892 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #892 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #892 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (schemaDefinition,) = _coconut.data_field_getters(1)  #892 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #892 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('schemaDefinition',))  #892 (line in Coconut source)
class RawType(_coconut_union_RawTypeDefinition, _coconut.NamedTuple("RawType", [("typeDefinition", 'TypeDefinition')]), _coconut.union_variant):  #893 (line in Coconut source)
    __slots__ = ()  #893 (line in Coconut source)
    _coconut_is_data = True  #893 (line in Coconut source)
    __match_args__ = ('typeDefinition',)  #893 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #893 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #893 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #893 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #893 (line in Coconut source)
    def __eq__(self, other):  #893 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #893 (line in Coconut source)
    def __hash__(self):  #893 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #893 (line in Coconut source)
    if not TYPE_CHECKING:  #893 (line in Coconut source)
        typeDefinition: TypeDefinition  #893 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #893 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #893 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #893 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #893 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #893 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (typeDefinition,) = _coconut.data_field_getters(1)  #893 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #893 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('typeDefinition',))  #893 (line in Coconut source)
class RawDirectiveDefinition(_coconut_union_RawTypeDefinition, _coconut.NamedTuple("RawDirectiveDefinition", [("directiveDefinition", 'DirectiveDefinition')]), _coconut.union_variant):  #894 (line in Coconut source)
    __slots__ = ()  #894 (line in Coconut source)
    _coconut_is_data = True  #894 (line in Coconut source)
    __match_args__ = ('directiveDefinition',)  #894 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #894 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #894 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #894 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #894 (line in Coconut source)
    def __eq__(self, other):  #894 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #894 (line in Coconut source)
    def __hash__(self):  #894 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #894 (line in Coconut source)
    if not TYPE_CHECKING:  #894 (line in Coconut source)
        directiveDefinition: DirectiveDefinition  #894 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #894 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #894 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #894 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #894 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #894 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (directiveDefinition,) = _coconut.data_field_getters(1)  #894 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #894 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('directiveDefinition',))  #894 (line in Coconut source)


if TYPE_CHECKING:  #884 (line in Coconut source)
    RawTypeDefinition: _coconut.typing.TypeAlias = RawSchemaDefinition | RawType | RawDirectiveDefinition  #884 (line in Coconut source)
else:  #884 (line in Coconut source)
    _coconut_union_RawTypeDefinition.__union_variants__ = (RawSchemaDefinition, RawType, RawDirectiveDefinition)  #884 (line in Coconut source)
    _coconut_union_RawTypeDefinition.__union__ = _coconut_union_RawTypeDefinition  #884 (line in Coconut source)
    RawTypeDefinition = _coconut_union_RawTypeDefinition  #884 (line in Coconut source)

class Schema(_coconut.NamedTuple("Schema", [("types", 'TypeDefinitions'), ("query", 'TypeDefinition'), ("mutation", 'Maybe[TypeDefinition]'), ("subscription", 'Maybe[TypeDefinition]'), ("directiveDefinitions", 'DirectivesDefinition')])):  #897 (line in Coconut source)
    """
    data Schema s = Schema
      { types :: TypeDefinitions s, query :: TypeDefinition OBJECT s,
        mutation :: Maybe (TypeDefinition OBJECT s),
        subscription :: Maybe (TypeDefinition OBJECT s),
        directiveDefinitions :: DirectivesDefinition s }
    """  #910 (line in Coconut source)

    __slots__ = ()  #897 (line in Coconut source)
    _coconut_is_data = True  #897 (line in Coconut source)
    __match_args__ = ('types', 'query', 'mutation', 'subscription', 'directiveDefinitions')  #897 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #897 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #897 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #897 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #897 (line in Coconut source)
    def __eq__(self, other):  #897 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #897 (line in Coconut source)
    def __hash__(self):  #897 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #897 (line in Coconut source)
    if not TYPE_CHECKING:  #897 (line in Coconut source)
        types: TypeDefinitions  #897 (line in Coconut source)
        query: TypeDefinition  #897 (line in Coconut source)
        mutation: Maybe[TypeDefinition]  #897 (line in Coconut source)
        subscription: Maybe[TypeDefinition]  #897 (line in Coconut source)
        directiveDefinitions: DirectivesDefinition  #897 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #897 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #897 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #897 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #897 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #897 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (types, query, mutation, subscription, directiveDefinitions,) = _coconut.data_field_getters(5)  #897 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #897 (line in Coconut source)
    def __new__(cls,  #897 (line in Coconut source)
        types: TypeDefinitions,  #898 (line in Coconut source)
        query: TypeDefinition,  #899 (line in Coconut source)
        mutation: Maybe[TypeDefinition]=nothing,  #900 (line in Coconut source)
        subscription: Maybe[TypeDefinition]=nothing,  #901 (line in Coconut source)
        directiveDefinitions: DirectivesDefinition=frozendict()):  #902 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (types, query, mutation, subscription, directiveDefinitions))  #897 (line in Coconut source)
    if not TYPE_CHECKING:  #897 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #897 (line in Coconut source)
        _field_defaults = {"mutation": __new__.__defaults__[0], "subscription": __new__.__defaults__[1], "directiveDefinitions": __new__.__defaults__[2]}  #897 (line in Coconut source)

    def roots(self) -> T.Mapping[OperationType, TypeDefinition]:  #912 (line in Coconut source)
        return {OPERATION_QUERY: self.query,  #913 (line in Coconut source)
            **maybe({}, lambda tp: {OPERATION_MUTATION: tp}, self.mutation),  #914 (line in Coconut source)
            **maybe({}, lambda tp: {OPERATION_SUBSCRIPTION: tp}, self.subscription)}  #915 (line in Coconut source)


    def allTypes(self) -> TypeDefinitions:  #918 (line in Coconut source)
        """
        typeDefinitions :: Schema s -> HashMap TypeName (TypeDefinition ANY s)
        """  #921 (line in Coconut source)
        return {**self.types, **{tp.typeName: tp for tp in self.roots().values()}}  #922 (line in Coconut source)


    @_coconut_tco  #924 (line in Coconut source)
    def lookupType(self, name: str) -> Maybe[TypeDefinition]:  #924 (line in Coconut source)
        """
        lookupDataType :: TypeName -> Schema s -> Maybe (TypeDefinition ANY s)
        """  #927 (line in Coconut source)
        _coconut_case_match_to_4 = (  #928 (line in Coconut source)
            ((self.types.get(name) if  #930 (line in Coconut source)
            (__coconut_none_coalesce_0__ := next((tp for tp in self.roots().values() if tp.typeName == name), None)) is None else __coconut_none_coalesce_0__)))  #929 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #932 (line in Coconut source)
        if TYPE_CHECKING:  #932 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #932 (line in Coconut source)
        if _coconut_case_match_to_4 is None:  #932 (line in Coconut source)
            _coconut_case_match_check_4 = True  #932 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #932 (line in Coconut source)
            return nothing  #932 (line in Coconut source)
        if TYPE_CHECKING:  #933 (line in Coconut source)
            tp = _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #933 (line in Coconut source)
            assert _coconut_case_match_to_4 is not None  #933 (line in Coconut source)
        tp = _coconut_case_match_to_4  #933 (line in Coconut source)
        return _coconut_tail_call_of(Just)(tp)  #933 (line in Coconut source)


    def possibleInterfaceTypes(self, name: str) -> _coconut.typing.Sequence[TypeDefinition]:  #935 (line in Coconut source)
        """
        possibleInterfaceTypes :: TypeName -> Schema s -> [TypeDefinition ANY s]
        -- the objects that implement it
        """  #939 (line in Coconut source)
        return sorted((  #940 (line in Coconut source)
                tp  #942 (line in Coconut source)
                for tp in self.allTypes().values()  #943 (line in Coconut source)
                if (_coconut.isinstance)(tp.typeContent, DataObject)  #944 (line in Coconut source)
                and name in (tp.typeName, *tp.typeContent.objectImplements)),  #945 (line in Coconut source)
            key=((lambda _coconut_obj: _coconut_obj.typeName) if TYPE_CHECKING else _coconut.operator.attrgetter("typeName")))  #947 (line in Coconut source)


    def possibleTypes(self, tp: TypeDefinition) -> _coconut.typing.Sequence[str]:  #950 (line in Coconut source)
        """
        possibleTypes :: TypeDefinition a s -> Schema s' -> [TypeName]
        -- which fragments can be of, where a value has type tp
        """  #954 (line in Coconut source)
        _coconut_case_match_to_5 = tp.typeContent  #955 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #956 (line in Coconut source)
        if TYPE_CHECKING:  #956 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #956 (line in Coconut source)
            _coconut_match_set_name_implements = _coconut.unmatched  #956 (line in Coconut source)
            implements = _coconut.unmatched  #956 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, DataObject):  #956 (line in Coconut source)
            _coconut_match_temp_128 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is DataObject and _coconut.len(_coconut_case_match_to_5) == 2 else _coconut_match_data_fields(_coconut_case_match_to_5, DataObject, 'DataObject', 2)  #956 (line in Coconut source)
            if _coconut_match_temp_128 is not None:  #956 (line in Coconut source)
                _coconut_match_set_name_implements = _coconut_match_temp_128[0]  #956 (line in Coconut source)
                _coconut_case_match_check_5 = True  #956 (line in Coconut source)
        if _coconut_case_match_check_5:  #956 (line in Coconut source)
            implements = _coconut_match_set_name_implements  #956 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #956 (line in Coconut source)
            return [tp.typeName, *implements]  #956 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  #957 (line in Coconut source)
            if TYPE_CHECKING:  #957 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #957 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, DataInterface):  #957 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is DataInterface and _coconut.len(_coconut_case_match_to_5) == 1 else _coconut_match_data_fields(_coconut_case_match_to_5, DataInterface, 'DataInterface', 1)  #957 (line in Coconut source)
                if _coconut_match_temp_129 is not None:  #957 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #957 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #957 (line in Coconut source)
                return [tp.typeName, *map(((lambda _coconut_obj: _coconut_obj.typeName) if TYPE_CHECKING else _coconut.operator.attrgetter("typeName")), self.possibleInterfaceTypes(tp.typeName))]  #958 (line in Coconut source)
        return [tp.typeName,]  #959 (line in Coconut source)


    def __renderGQL__(self) -> str:  #961 (line in Coconut source)
        _coconut_where_roots_0 = self.roots()  #977 (line in Coconut source)


        return "\n".join([  #962 (line in Coconut source)
            *map(render, self.directiveDefinitions.values()),  #963 (line in Coconut source)
            *map(render, sorted(  #964 (line in Coconut source)
                (tp for tp in self.types.values() if isNotSystemTypeName(tp.typeName)),  #965 (line in Coconut source)
                key=lambda tp: (tp.typeContent._order(), tp.typeName))),  #966 (line in Coconut source)
            *map(render, self.roots().values()), *(()  #968 (line in Coconut source)
                if all((_coconut_where_roots_0[op].typeName == _default_names[op] for op in _coconut_where_roots_0))  #971 (line in Coconut source)
                else ["schema" + _block(  #972 (line in Coconut source)
                    (f"{op}: {tp.typeName}" for op, tp in _coconut_where_roots_0.items())  #973 (line in Coconut source)
                ) + "\n",])])  #974 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('types', 'query', 'mutation', 'subscription', 'directiveDefinitions'))  #977 (line in Coconut source)

_default_names: T.Mapping[OperationType, str] = {  #980 (line in Coconut source)
    OPERATION_QUERY: "Query",  #981 (line in Coconut source)
    OPERATION_MUTATION: "Mutation",  #982 (line in Coconut source)
    OPERATION_SUBSCRIPTION: "Subscription"}  #983 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #980 (line in Coconut source)


@_coconut_tco  #987 (line in Coconut source)
def _select_root(  #987 (line in Coconut source)
    types: _coconut.typing.Sequence[TypeDefinition],  #988 (line in Coconut source)
    op: OperationType,  #989 (line in Coconut source)
    name: str  #990 (line in Coconut source)
    ) -> GQLResult[Maybe[TypeDefinition]]:  #991 (line in Coconut source)
    _coconut_case_match_to_6 = next((tp for tp in types if tp.typeName == name), None)  #992 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #993 (line in Coconut source)
    if TYPE_CHECKING:  #993 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #993 (line in Coconut source)
    if _coconut_case_match_to_6 is None:  #993 (line in Coconut source)
        _coconut_case_match_check_6 = True  #993 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #993 (line in Coconut source)
        return _coconut_tail_call_of(Success)(nothing)  #993 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #994 (line in Coconut source)
        if TYPE_CHECKING:  #994 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #994 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut.unmatched  #994 (line in Coconut source)
            tp = _coconut.unmatched  #994 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, TypeDefinition):  #994 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_case_match_to_6  #994 (line in Coconut source)
            _coconut_match_temp_130 = _coconut_match_data_fields(_coconut_case_match_to_6, TypeDefinition, 'TypeDefinition', 2, star=True)  #994 (line in Coconut source)
            if _coconut_match_temp_130 is not None:  #994 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_temp_130[1]  #994 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_131, DataObject):  #994 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_temp_131 if _coconut_type(_coconut_match_temp_131) is DataObject and _coconut.len(_coconut_match_temp_131) == 2 else _coconut_match_data_fields(_coconut_match_temp_131, DataObject, 'DataObject', 2)  #994 (line in Coconut source)
                    if _coconut_match_temp_132 is not None:  #994 (line in Coconut source)
                        _coconut_case_match_check_6 = True  #994 (line in Coconut source)
        if _coconut_case_match_check_6:  #994 (line in Coconut source)
            tp = _coconut_match_set_name_tp  #994 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #994 (line in Coconut source)
            return _coconut_tail_call_of(Success)(Just(tp))  #994 (line in Coconut source)
    return _coconut_tail_call_of(failed)(  #995 (line in Coconut source)
        f"{op} root type must be Object type if provided, it cannot be {quoted(name)}")  #996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_select_root)  #987 (line in Coconut source)


@_coconut_tco  #1000 (line in Coconut source)
def defineSchemaWith(  #1000 (line in Coconut source)
    types: _coconut.typing.Sequence[TypeDefinition],  #1001 (line in Coconut source)
    query: Maybe[TypeDefinition],  #1002 (line in Coconut source)
    mutation: Maybe[TypeDefinition],  #1003 (line in Coconut source)
    subscription: Maybe[TypeDefinition]  #1004 (line in Coconut source)
    ) -> GQLResult[Schema]:  #1005 (line in Coconut source)
    """
    defineSchemaWith :: [TypeDefinition cat s] -> (Maybe …, Maybe …, Maybe …) -> f (Schema s)
    """  #1008 (line in Coconut source)
    _coconut_case_match_to_7 = query  #1009 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #1010 (line in Coconut source)
    if TYPE_CHECKING:  #1010 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1010 (line in Coconut source)
        _coconut_match_set_name_root = _coconut.unmatched  #1010 (line in Coconut source)
        root = _coconut.unmatched  #1010 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1010 (line in Coconut source)
        _coconut_match_temp_133 = _coconut_match_fields(_coconut_case_match_to_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #1010 (line in Coconut source)
        if _coconut_match_temp_133 is not None:  #1010 (line in Coconut source)
            _coconut_match_set_name_root = _coconut_match_temp_133[0]  #1010 (line in Coconut source)
            _coconut_case_match_check_7 = True  #1010 (line in Coconut source)
    if _coconut_case_match_check_7:  #1010 (line in Coconut source)
        root = _coconut_match_set_name_root  #1010 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #1010 (line in Coconut source)
        if TYPE_CHECKING:  #1010 (line in Coconut source)
            assert _coconut.isinstance(query, Just)  #1010 (line in Coconut source)
        _coconut_where_names_0 = {  #1013 (line in Coconut source)
            tp.x.typeName  #1014 (line in Coconut source)
            for tp in (query, mutation, subscription)  #1015 (line in Coconut source)
            if (isinstance)(tp, Just)}  #1016 (line in Coconut source)
        return _coconut_tail_call_of(toTypeDefinitions(  #1010 (line in Coconut source)
            (tp for tp in types if tp.typeName not in _coconut_where_names_0)  #1011 (line in Coconut source)
            ).__fmap__)(lambda others: Schema(others, root, mutation, subscription))  #1012 (line in Coconut source)

    if _coconut_case_match_check_7 is False:  #1018 (line in Coconut source)
        if TYPE_CHECKING:  #1018 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1018 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1018 (line in Coconut source)
            _coconut_match_temp_134 = _coconut_match_fields(_coconut_case_match_to_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1018 (line in Coconut source)
            if _coconut_match_temp_134 is not None:  #1018 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1018 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1018 (line in Coconut source)
            return _coconut_tail_call_of(failed)("Query root type must be provided.")  #1018 (line in Coconut source)


    if _coconut_case_match_check_7 is False:  #1009 (line in Coconut source)
        if TYPE_CHECKING:  #1009 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1009 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1009 (line in Coconut source)
                _coconut.match_already_handled()  #1009 (line in Coconut source)
            else:  #1009 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #1009 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #1009 (line in Coconut source)

    raise _coconut_MatchError('match query:', _coconut_case_match_to_7)  #1009 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defineSchemaWith)  #1000 (line in Coconut source)


@_coconut_tco  #1021 (line in Coconut source)
def buildSchema(  #1021 (line in Coconut source)
    definition: Maybe[SchemaDefinition],  #1022 (line in Coconut source)
    types: _coconut.typing.Sequence[TypeDefinition],  #1023 (line in Coconut source)
    directives: DirectivesDefinition  #1024 (line in Coconut source)
    ) -> GQLResult[Schema]:  #1025 (line in Coconut source)
    """
    buildSchema :: (Maybe SchemaDefinition, [TypeDefinition ANY s], DirectivesDefinition s) -> m (Schema s)
    """  #1028 (line in Coconut source)
    @_coconut_tco  #1029 (line in Coconut source)
    def _coconut_where_root_0(op: OperationType) -> GQLResult[Maybe[TypeDefinition]]:  #1034 (line in Coconut source)
        _coconut_case_match_to_8 = definition  #1035 (line in Coconut source)
        if not TYPE_CHECKING:  #1036 (line in Coconut source)
            _coconut_match_temp_135 = _coconut_sentinel  #1036 (line in Coconut source)
        _coconut_case_match_check_8 = False  # type: _coconut.bool  #1036 (line in Coconut source)
        if TYPE_CHECKING:  #1036 (line in Coconut source)
            _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1036 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1036 (line in Coconut source)
            _coconut_match_temp_136 = _coconut_match_fields(_coconut_case_match_to_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1036 (line in Coconut source)
            if _coconut_match_temp_136 is not None:  #1036 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1036 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1036 (line in Coconut source)
            return _coconut_tail_call_of(_select_root)(types, op, _default_names[op])  #1036 (line in Coconut source)
        if _coconut_case_match_check_8 is False:  #1037 (line in Coconut source)
            if TYPE_CHECKING:  #1037 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1037 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut.unmatched  #1037 (line in Coconut source)
                roots = _coconut.unmatched  #1037 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1037 (line in Coconut source)
                _coconut_match_temp_135 = _coconut_match_fields(_coconut_case_match_to_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #1037 (line in Coconut source)
                if _coconut_match_temp_135 is not None:  #1037 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut_match_temp_135[0]  #1037 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_137, SchemaDefinition):  #1037 (line in Coconut source)
                        _coconut_match_temp_138 = _coconut_match_temp_137 if _coconut_type(_coconut_match_temp_137) is SchemaDefinition and _coconut.len(_coconut_match_temp_137) == 2 else _coconut_match_data_fields(_coconut_match_temp_137, SchemaDefinition, 'SchemaDefinition', 2)  #1037 (line in Coconut source)
                        if _coconut_match_temp_138 is not None:  #1037 (line in Coconut source)
                            _coconut_match_set_name_roots = _coconut_match_temp_138[1]  #1037 (line in Coconut source)
                            _coconut_case_match_check_8 = True  #1037 (line in Coconut source)
            if _coconut_case_match_check_8:  #1037 (line in Coconut source)
                roots = _coconut_match_set_name_roots  #1037 (line in Coconut source)
            if _coconut_case_match_check_8 and not (op not in roots):  #1037 (line in Coconut source)
                _coconut_case_match_check_8 = False  #1037 (line in Coconut source)

            if _coconut_case_match_check_8 is True:  #1037 (line in Coconut source)
                if TYPE_CHECKING:  #1037 (line in Coconut source)
                    assert op not in roots  #1037 (line in Coconut source)
                return _coconut_tail_call_of(Success)(  #1037 (line in Coconut source)
                    nothing)  #1038 (line in Coconut source)
        if _coconut_case_match_check_8 is False:  #1040 (line in Coconut source)
            if TYPE_CHECKING:  #1040 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1040 (line in Coconut source)
                _coconut_match_set_name_roots = _coconut.unmatched  #1040 (line in Coconut source)
                roots = _coconut.unmatched  #1040 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_match_temp_135 is _coconut_case_match_to_8 or _coconut.isinstance(_coconut_case_match_to_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #1040 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_fields(_coconut_case_match_to_8, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_135 is not _coconut_case_match_to_8 else _coconut_case_match_to_8  # type: _coconut_matched_fields  #1040 (line in Coconut source)
                if _coconut_match_temp_139 is not None:  #1040 (line in Coconut source)
                    _coconut_match_temp_140 = _coconut_match_temp_139[0]  #1040 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_140, SchemaDefinition):  #1040 (line in Coconut source)
                        _coconut_match_temp_141 = _coconut_match_temp_140 if _coconut_type(_coconut_match_temp_140) is SchemaDefinition and _coconut.len(_coconut_match_temp_140) == 2 else _coconut_match_data_fields(_coconut_match_temp_140, SchemaDefinition, 'SchemaDefinition', 2)  #1040 (line in Coconut source)
                        if _coconut_match_temp_141 is not None:  #1040 (line in Coconut source)
                            _coconut_match_set_name_roots = _coconut_match_temp_141[1]  #1040 (line in Coconut source)
                            _coconut_case_match_check_8 = True  #1040 (line in Coconut source)
            if _coconut_case_match_check_8:  #1040 (line in Coconut source)
                roots = _coconut_match_set_name_roots  #1040 (line in Coconut source)
            if _coconut_case_match_check_8 is True:  #1040 (line in Coconut source)
                return _coconut_tail_call_of(_select_root(  #1040 (line in Coconut source)
                    types, op, roots[op].rootOperationTypeDefinitionName  #1041 (line in Coconut source)
                    ).__bind__)(lambda found: (  #1042 (line in Coconut source)
                    Success(found)  #1043 (line in Coconut source)
                    if (isinstance)(found, Just)  #1044 (line in Coconut source)
                    else failed(  #1045 (line in Coconut source)
                        f"Unknown type {quoted(roots[op].rootOperationTypeDefinitionName)}.")))  #1046 (line in Coconut source)


        if _coconut_case_match_check_8 is False:  #1035 (line in Coconut source)
            if TYPE_CHECKING:  #1035 (line in Coconut source)
                roots = _coconut_sentinel  #1035 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1035 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1035 (line in Coconut source)
                    _coconut.match_already_handled()  #1035 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_8, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #1035 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_8)  #1035 (line in Coconut source)
                    _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_8))[0]  #1035 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_4, SchemaDefinition):  #1035 (line in Coconut source)
                        _coconut.match_already_handled()  #1035 (line in Coconut source)
                    else:  #1035 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #1035 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_4)  #1035 (line in Coconut source)
                else:  #1035 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_8)  #1035 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_8)  #1035 (line in Coconut source)

        raise _coconut_MatchError('match definition:', _coconut_case_match_to_8)  #1035 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_root_0, None, lambda: {"OperationType": lambda: OperationType, "GQLResult": lambda: GQLResult, "Maybe": lambda: Maybe, "TypeDefinition": lambda: TypeDefinition})  #1034 (line in Coconut source)


    return _coconut_tail_call_of(each(_coconut_where_root_0, _default_names)  #1029 (line in Coconut source)
        .__bind__(lambda roots: defineSchemaWith(types, *roots))  #1031 (line in Coconut source)
        .__fmap__)(_coconut.operator.methodcaller("_replace", directiveDefinitions=directives))  #1032 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildSchema)  #1021 (line in Coconut source)


@_coconut_tco  #1051 (line in Coconut source)
def _merged_root(x: TypeDefinition, y: TypeDefinition) -> GQLResult[TypeDefinition]:  #1051 (line in Coconut source)
    _coconut_case_match_to_9 = (x.typeContent, y.typeContent)  #1052 (line in Coconut source)
    _coconut_case_match_check_9 = False  # type: _coconut.bool  #1053 (line in Coconut source)
    if TYPE_CHECKING:  #1053 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_9,)))  #1053 (line in Coconut source)
        _coconut_match_set_name_i1 = _coconut.unmatched  #1053 (line in Coconut source)
        _coconut_match_set_name_fields1 = _coconut.unmatched  #1053 (line in Coconut source)
        _coconut_match_set_name_i2 = _coconut.unmatched  #1053 (line in Coconut source)
        _coconut_match_set_name_fields2 = _coconut.unmatched  #1053 (line in Coconut source)
        i1 = _coconut.unmatched  #1053 (line in Coconut source)
        fields1 = _coconut.unmatched  #1053 (line in Coconut source)
        i2 = _coconut.unmatched  #1053 (line in Coconut source)
        fields2 = _coconut.unmatched  #1053 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_9, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_9, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_9) == 2):  #1053 (line in Coconut source)
        _coconut_match_temp_142 = _coconut_case_match_to_9[0]  #1053 (line in Coconut source)
        _coconut_match_temp_143 = _coconut_case_match_to_9[1]  #1053 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_142, DataObject)) and (_coconut.isinstance(_coconut_match_temp_143, DataObject)):  #1053 (line in Coconut source)
            _coconut_match_temp_144 = _coconut_match_temp_142 if _coconut_type(_coconut_match_temp_142) is DataObject and _coconut.len(_coconut_match_temp_142) == 2 else _coconut_match_data_fields(_coconut_match_temp_142, DataObject, 'DataObject', 2)  #1053 (line in Coconut source)
            _coconut_match_temp_145 = _coconut_match_temp_143 if _coconut_type(_coconut_match_temp_143) is DataObject and _coconut.len(_coconut_match_temp_143) == 2 else _coconut_match_data_fields(_coconut_match_temp_143, DataObject, 'DataObject', 2)  #1053 (line in Coconut source)
            if (_coconut_match_temp_144 is not None) and (_coconut_match_temp_145 is not None):  #1053 (line in Coconut source)
                _coconut_match_set_name_i1 = _coconut_match_temp_144[0]  #1053 (line in Coconut source)
                _coconut_match_set_name_fields1 = _coconut_match_temp_144[1]  #1053 (line in Coconut source)
                _coconut_match_set_name_i2 = _coconut_match_temp_145[0]  #1053 (line in Coconut source)
                _coconut_match_set_name_fields2 = _coconut_match_temp_145[1]  #1053 (line in Coconut source)
                _coconut_case_match_check_9 = True  #1053 (line in Coconut source)
    if _coconut_case_match_check_9:  #1053 (line in Coconut source)
        i1 = _coconut_match_set_name_i1  #1053 (line in Coconut source)
        fields1 = _coconut_match_set_name_fields1  #1053 (line in Coconut source)
        i2 = _coconut_match_set_name_i2  #1053 (line in Coconut source)
        fields2 = _coconut_match_set_name_fields2  #1053 (line in Coconut source)
    if _coconut_case_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_9, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_9, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_9, _coconut.str_like_types)):  #1053 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (DataObject(i1, fields1), DataObject(i2, fields2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1053 (line in Coconut source)
    if _coconut_case_match_check_9 is True:  #1053 (line in Coconut source)
        return _coconut_tail_call_of(merged(  #1053 (line in Coconut source)
            fields1, fields2, ((lambda _coconut_obj: _coconut_obj.fieldName) if TYPE_CHECKING else _coconut.operator.attrgetter("fieldName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision"))  #1054 (line in Coconut source)
            ).__fmap__)(lambda fields: y._replace(typeContent=DataObject([*i1, *i2], fields)))  #1055 (line in Coconut source)
    return _coconut_tail_call_of(failed)(y.nameCollision())  #1056 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged_root)  #1051 (line in Coconut source)


if TYPE_CHECKING:  #1059 (line in Coconut source)
    @_coconut_tco  #1059 (line in Coconut source)
    def _merged_optional(x: Maybe[TypeDefinition], y: Maybe[TypeDefinition]) -> GQLResult[Maybe[TypeDefinition]]:  #1059 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #1059 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1059 (line in Coconut source)
                pass  #1059 (line in Coconut source)
            elif _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #1059 (line in Coconut source)
                _coconut.match_unhandled(x)  #1059 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1059 (line in Coconut source)
                    pass  #1059 (line in Coconut source)
                else:  #1059 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #1059 (line in Coconut source)
            else:  #1059 (line in Coconut source)
                _coconut.match_unhandled(x)  #1059 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1059 (line in Coconut source)
                    pass  #1059 (line in Coconut source)
                else:  #1059 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #1059 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1064 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1065 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1066 (line in Coconut source)
        if _coconut.isinstance(x, Just) and _coconut.isinstance(y, Just):  #1064 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #1064 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(y))[0]  #1064 (line in Coconut source)
            return _merged_root(_coconut_case_x_2, _coconut_case_y_0).__fmap__(Just)  #1064 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1065 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #1065 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #1065 (line in Coconut source)
            return Success(_coconut_case_y_1)  #1065 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1066 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_2):  #1066 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #1066 (line in Coconut source)
            return Success(_coconut_case_x_3)  #1066 (line in Coconut source)


        raise _coconut.NotImplementedError  #1059 (line in Coconut source)
else:  #1059 (line in Coconut source)
    @_coconut_tco  #1059 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Maybe[TypeDefinition]', "y": 'Maybe[TypeDefinition]', "return": 'GQLResult[Maybe[TypeDefinition]]'})  #1059 (line in Coconut source)
    def _merged_optional(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1059 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #1059 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1059 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1059 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1059 (line in Coconut source)
        if not _coconut_match_check_9:  #1064 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1064 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[0]  #1064 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[1]  #1064 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_146, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_147, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #1064 (line in Coconut source)
                    _coconut_match_temp_148 = _coconut_match_fields(_coconut_match_temp_146, Just, 'Just', 1)  # type: _coconut_matched_fields  #1064 (line in Coconut source)
                    _coconut_match_temp_149 = _coconut_match_fields(_coconut_match_temp_147, Just, 'Just', 1)  # type: _coconut_matched_fields  #1064 (line in Coconut source)
                    if (_coconut_match_temp_148 is not None) and (_coconut_match_temp_149 is not None):  #1064 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_148[0]  #1064 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_149[0]  #1064 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1064 (line in Coconut source)
                            _coconut_match_check_9 = True  #1064 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_148 is None:  #1064 (line in Coconut source)
                        _coconut_match_check_9 = None  #1064 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_146, Just, 'Just', 1, ())  #1064 (line in Coconut source)
            if _coconut_match_check_9:  #1064 (line in Coconut source)
                x = _coconut_match_set_name_x  #1064 (line in Coconut source)
                y = _coconut_match_set_name_y  #1064 (line in Coconut source)

                return _coconut_tail_call_of(_merged_root(x, y).__fmap__)(Just)  #1064 (line in Coconut source)

        if not _coconut_match_check_9:  #1065 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1065 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #1065 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[0]  #1065 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #1065 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_150, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1065 (line in Coconut source)
                    _coconut_match_temp_152 = _coconut_match_fields(_coconut_match_temp_150, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1065 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_151  #1065 (line in Coconut source)
                    if _coconut_match_temp_152 is not None:  #1065 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1065 (line in Coconut source)
                            _coconut_match_check_9 = True  #1065 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_152 is None:  #1065 (line in Coconut source)
                        _coconut_match_check_9 = None  #1065 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_150, Nothing, 'Nothing', 0, ())  #1065 (line in Coconut source)
            if _coconut_match_check_9:  #1065 (line in Coconut source)
                y = _coconut_match_set_name_y  #1065 (line in Coconut source)

                return _coconut_tail_call_of(Success)(y)  #1065 (line in Coconut source)

        if not _coconut_match_check_9:  #1066 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1066 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #1066 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #1066 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_args[1]  #1066 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_153, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1066 (line in Coconut source)
                    _coconut_match_temp_154 = _coconut_match_fields(_coconut_match_temp_153, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1066 (line in Coconut source)
                    if _coconut_match_temp_154 is not None:  #1066 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1066 (line in Coconut source)
                            _coconut_match_check_9 = True  #1066 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_154 is None:  #1066 (line in Coconut source)
                        _coconut_match_check_9 = None  #1066 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_153, Nothing, 'Nothing', 0, ())  #1066 (line in Coconut source)
            if _coconut_match_check_9:  #1066 (line in Coconut source)
                x = _coconut_match_set_name_x  #1066 (line in Coconut source)

                return _coconut_tail_call_of(Success)(x)  #1066 (line in Coconut source)



        if not _coconut_match_check_9:  #1059 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merged_optional', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_4)  #1059 (line in Coconut source)




@_coconut_tco  #1069 (line in Coconut source)
def mergeSchema(xs: Schema, ys: Schema) -> GQLResult[Schema]:  #1069 (line in Coconut source)
    """
    (<:>) :: Schema s -> Schema s -> m (Schema s)
    -- with the types of both, and the fields of both's operations
    """  #1073 (line in Coconut source)
    _coconut_where__parts_0: _coconut.typing.Sequence[T.Any] = [  #1075 (line in Coconut source)
        merged(xs.types, ys.types, ((lambda _coconut_obj: _coconut_obj.typeName) if TYPE_CHECKING else _coconut.operator.attrgetter("typeName")), ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision"))),  #1076 (line in Coconut source)
        _merged_root(xs.query, ys.query),  #1077 (line in Coconut source)
        _merged_optional(xs.mutation, ys.mutation),  #1078 (line in Coconut source)
        _merged_optional(xs.subscription, ys.subscription),  #1079 (line in Coconut source)
        merged(  #1080 (line in Coconut source)
            xs.directiveDefinitions,  #1081 (line in Coconut source)
            ys.directiveDefinitions,  #1082 (line in Coconut source)
            ((lambda _coconut_obj: _coconut_obj.directiveDefinitionName) if TYPE_CHECKING else _coconut.operator.attrgetter("directiveDefinitionName")),  #1083 (line in Coconut source)
            ((lambda _coconut_obj: _coconut_obj.nameCollision()) if TYPE_CHECKING else _coconut.operator.methodcaller("nameCollision")))]  #1084 (line in Coconut source)


    return _coconut_tail_call_of(each(ident, _coconut_where__parts_0).__fmap__)(lambda parts: Schema(*parts))  #1074 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeSchema)  #1069 (line in Coconut source)


__all__ = [  #1089 (line in Coconut source)
    "Argument",  #1090 (line in Coconut source)
    "Arguments",  #1091 (line in Coconut source)
    "ArgumentsDefinition",  #1092 (line in Coconut source)
    "BaseType",  #1093 (line in Coconut source)
    "buildSchema",  #1094 (line in Coconut source)
    "DataEnum",  #1095 (line in Coconut source)
    "DataInputObject",  #1096 (line in Coconut source)
    "DataInputUnion",  #1097 (line in Coconut source)
    "DataInterface",  #1098 (line in Coconut source)
    "DataObject",  #1099 (line in Coconut source)
    "DataScalar",  #1100 (line in Coconut source)
    "DataUnion",  #1101 (line in Coconut source)
    "decodeScientific",  #1102 (line in Coconut source)
    "DefaultInputValue",  #1103 (line in Coconut source)
    "defineSchemaWith",  #1104 (line in Coconut source)
    "Directive",  #1105 (line in Coconut source)
    "DirectiveDefinition",  #1106 (line in Coconut source)
    "DirectiveLocation",  #1107 (line in Coconut source)
    "directiveLocations",  #1108 (line in Coconut source)
    "Directives",  #1109 (line in Coconut source)
    "DirectivesDefinition",  #1110 (line in Coconut source)
    "Enum",  #1111 (line in Coconut source)
    "EnumValue",  #1112 (line in Coconut source)
    "ExecutableDocument",  #1113 (line in Coconut source)
    "Field",  #1114 (line in Coconut source)
    "FieldArgs",  #1115 (line in Coconut source)
    "fieldArguments",  #1116 (line in Coconut source)
    "FieldContent",  #1117 (line in Coconut source)
    "FieldDefinition",  #1118 (line in Coconut source)
    "FieldsDefinition",  #1119 (line in Coconut source)
    "Fragment",  #1120 (line in Coconut source)
    "Fragments",  #1121 (line in Coconut source)
    "fromElems",  #1122 (line in Coconut source)
    "getOperationName",  #1123 (line in Coconut source)
    "InlineFragment",  #1124 (line in Coconut source)
    "isInputType",  #1125 (line in Coconut source)
    "isLeaf",  #1126 (line in Coconut source)
    "isNotSystemFieldName",  #1127 (line in Coconut source)
    "isNotSystemTypeName",  #1128 (line in Coconut source)
    "isOutputType",  #1129 (line in Coconut source)
    "isValidName",  #1130 (line in Coconut source)
    "kindOf",  #1131 (line in Coconut source)
    "List",  #1132 (line in Coconut source)
    "lookupDeprecated",  #1133 (line in Coconut source)
    "lookupDeprecatedReason",  #1134 (line in Coconut source)
    "merged",  #1135 (line in Coconut source)
    "mergeSchema",  #1136 (line in Coconut source)
    "mkBaseType",  #1137 (line in Coconut source)
    "mkInputUnionFields",  #1138 (line in Coconut source)
    "mkMaybeType",  #1139 (line in Coconut source)
    "mkScalar",  #1140 (line in Coconut source)
    "Object",  #1141 (line in Coconut source)
    "Operation",  #1142 (line in Coconut source)
    "OPERATION_MUTATION",  #1143 (line in Coconut source)
    "OPERATION_QUERY",  #1144 (line in Coconut source)
    "OPERATION_SUBSCRIPTION",  #1145 (line in Coconut source)
    "OperationType",  #1146 (line in Coconut source)
    "RawDirectiveDefinition",  #1147 (line in Coconut source)
    "RawSchemaDefinition",  #1148 (line in Coconut source)
    "RawType",  #1149 (line in Coconut source)
    "RawTypeDefinition",  #1150 (line in Coconut source)
    "render",  #1151 (line in Coconut source)
    "replaceValue",  #1152 (line in Coconut source)
    "ResolvedVariable",  #1153 (line in Coconut source)
    "RootOperation",  #1154 (line in Coconut source)
    "Scalar",  #1155 (line in Coconut source)
    "ScalarDefinition",  #1156 (line in Coconut source)
    "ScalarValue",  #1157 (line in Coconut source)
    "Schema",  #1158 (line in Coconut source)
    "SchemaDefinition",  #1159 (line in Coconut source)
    "Selection",  #1160 (line in Coconut source)
    "SelectionContent",  #1161 (line in Coconut source)
    "Selections",  #1162 (line in Coconut source)
    "SelectionSet",  #1163 (line in Coconut source)
    "Spread",  #1164 (line in Coconut source)
    "toArguments",  #1165 (line in Coconut source)
    "toArgumentsDefinition",  #1166 (line in Coconut source)
    "toDirectives",  #1167 (line in Coconut source)
    "toDirectivesDefinition",  #1168 (line in Coconut source)
    "toFields",  #1169 (line in Coconut source)
    "toFragments",  #1170 (line in Coconut source)
    "toTypeDefinitions",  #1171 (line in Coconut source)
    "toUnionMembers",  #1172 (line in Coconut source)
    "toVariables",  #1173 (line in Coconut source)
    "TypeContent",  #1174 (line in Coconut source)
    "TypeDefinition",  #1175 (line in Coconut source)
    "TypeDefinitions",  #1176 (line in Coconut source)
    "TypeList",  #1177 (line in Coconut source)
    "TypeRef",  #1178 (line in Coconut source)
    "TypeWrapper",  #1179 (line in Coconut source)
    "UnionMember",  #1180 (line in Coconut source)
    "UnionSelection",  #1181 (line in Coconut source)
    "UnionTag",  #1182 (line in Coconut source)
    "UnionTypeDefinition",  #1183 (line in Coconut source)
    "unitFieldName",  #1184 (line in Coconut source)
    "unitTypeName",  #1185 (line in Coconut source)
    "Value",  #1186 (line in Coconut source)
    "Variable",  #1187 (line in Coconut source)
    "VariableDefinitions",  #1188 (line in Coconut source)
    "VariableValue"]  #1189 (line in Coconut source)

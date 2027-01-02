#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7889584

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Yaml/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Yaml.Internal: between YAML's events and JSON's values. Data.Yaml has
what most programs need.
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #12 (line in Coconut source)
from prelude.Data.Aeson import Array  #13 (line in Coconut source)
from prelude.Data.Aeson import Bool  #13 (line in Coconut source)
from prelude.Data.Aeson import Null  #13 (line in Coconut source)
from prelude.Data.Aeson import Number  #13 (line in Coconut source)
from prelude.Data.Aeson import Object  #13 (line in Coconut source)
from prelude.Data.Aeson import String  #13 (line in Coconut source)
from prelude.Data.Aeson import Value  #13 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #13 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #13 (line in Coconut source)
from prelude.Data.Aeson import _float_or_exact  #13 (line in Coconut source)
from prelude.Data.Aeson import _with_path_prefix  #13 (line in Coconut source)
from prelude.Data.Aeson import _written  #13 (line in Coconut source)
from prelude.Data.Aeson.Types import Index  #27 (line in Coconut source)
from prelude.Data.Aeson.Types import JSONPathElement  #27 (line in Coconut source)
from prelude.Data.Aeson.Types import Key  #27 (line in Coconut source)
from prelude.Data.Aeson.Types import formatError  #27 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #28 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #28 (line in Coconut source)
from prelude.Data.Conduit import runConduitRes  #28 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  #29 (line in Coconut source)
from prelude.Text.Libyaml.Types import Anchor  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import AnchorName  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import AnyMapping  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import AnySequence  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import BoolTag  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import DoubleQuoted  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import Event  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventAlias  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentEnd  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentStart  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingEnd  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingStart  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventScalar  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceEnd  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceStart  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamEnd  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamStart  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import Folded  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import IntTag  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import Literal  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import NoTag  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import NullTag  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import PlainNoTag  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import SingleQuoted  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import StrTag  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import Style  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import Tag  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import YamlException  #30 (line in Coconut source)
from prelude.Text.Libyaml.Types import YamlParseException  #30 (line in Coconut source)


# Errors:


class ParseException(Exception):  #66 (line in Coconut source)
    """
    data ParseException = NonScalarKey | UnknownAlias AnchorName | UnexpectedEvent (Maybe Event) (Maybe Event)
                        | InvalidYaml (Maybe YamlException) | MultipleDocuments | AesonException String
                        | OtherParseException SomeException | NonStringKey JSONPath
                        | NonStringKeyAlias AnchorName Value | CyclicIncludes
                        | LoadSettingsException FilePath ParseException
    -- each of these is a subclass. str gives what prettyPrintParseException does.
    """  #74 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #76 (line in Coconut source)
        return (type(self) is type(other) and self.args == other.args)  #77 (line in Coconut source)


    def __hash__(self) -> int:  #80 (line in Coconut source)
        return hash((type(self), show(self.args)))  #80 (line in Coconut source)


    def __repr__(self) -> str:  #82 (line in Coconut source)
        return " ".join([type(self).__name__, *((map)((lambda x: f"({show(x)})"), self.args))])  #83 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #83 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #83 (line in Coconut source)

class NonScalarKey(ParseException):  #86 (line in Coconut source)
    def __str__(self) -> str:  #87 (line in Coconut source)
        return "Non scalar key"  #87 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #87 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #87 (line in Coconut source)

class UnknownAlias(ParseException):  #90 (line in Coconut source)
    """An alias to something that has no anchor before it."""  #91 (line in Coconut source)
    __match_args__ = ("name",)  #92 (line in Coconut source)

    def __init__(self, name: AnchorName) -> None:  #94 (line in Coconut source)
        super().__init__(name)  #95 (line in Coconut source)
        self.name = name  # NOQA (an exception's fields)  #96 (line in Coconut source)


    def __str__(self) -> str:  #98 (line in Coconut source)
        return f"Unknown alias `{self.name}`"  #98 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #98 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #98 (line in Coconut source)

class UnexpectedEvent(ParseException):  #101 (line in Coconut source)
    """An event that can't come where it is, and the one that should have."""  #102 (line in Coconut source)
    __match_args__ = ("received", "expected")  #103 (line in Coconut source)

    def __init__(self, received: Maybe[Event], expected: Maybe[Event]) -> None:  #105 (line in Coconut source)
        super().__init__(received, expected)  #106 (line in Coconut source)
        self.received = received  # NOQA (an exception's fields)  #107 (line in Coconut source)
        self.expected = expected  # NOQA (an exception's fields)  #108 (line in Coconut source)


    def __str__(self) -> str:  #110 (line in Coconut source)
        return f"Unexpected event: expected\n  {show(self.expected)}\nbut received\n  {show(self.received)}\n"  #111 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #111 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #111 (line in Coconut source)

class InvalidYaml(ParseException):  #114 (line in Coconut source)
    """Something that isn't YAML."""  #115 (line in Coconut source)
    __match_args__ = ("reason",)  #116 (line in Coconut source)

    def __init__(self, reason: Maybe[YamlException]) -> None:  #118 (line in Coconut source)
        super().__init__(reason)  #119 (line in Coconut source)
        self.reason = reason  # NOQA (an exception's fields)  #120 (line in Coconut source)


    def __str__(self) -> str:  #122 (line in Coconut source)
        _coconut_case_match_to_0 = self.reason  #123 (line in Coconut source)
        if not TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #124 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        if not TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #124 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #124 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut.unmatched  #124 (line in Coconut source)
                _coconut_match_set_name_context = _coconut.unmatched  #124 (line in Coconut source)
                _coconut_match_set_name_mark = _coconut.unmatched  #124 (line in Coconut source)
                problem = _coconut.unmatched  #124 (line in Coconut source)
                context = _coconut.unmatched  #124 (line in Coconut source)
                mark = _coconut.unmatched  #124 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #124 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #124 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0[0]  #124 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, YamlParseException if TYPE_CHECKING or _coconut_type(YamlParseException) is _coconut_type else _coconut_checkable(YamlParseException)):  #124 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, YamlParseException, 'YamlParseException', 3)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #124 (line in Coconut source)
                            _coconut_match_set_name_problem = _coconut_match_temp_2[0]  #124 (line in Coconut source)
                            _coconut_match_set_name_context = _coconut_match_temp_2[1]  #124 (line in Coconut source)
                            _coconut_match_set_name_mark = _coconut_match_temp_2[2]  #124 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_case_match_check_0:  #124 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #124 (line in Coconut source)
                context = _coconut_match_set_name_context  #124 (line in Coconut source)
                mark = _coconut_match_set_name_mark  #124 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
            return f"YAML parse exception at line {mark.yamlLine}, column {mark.yamlColumn}" + (  #125 (line in Coconut source)
                f",\n{context}" if context else ""  #126 (line in Coconut source)
                ) + f":\n{problem}"  #127 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #128 (line in Coconut source)
                if TYPE_CHECKING:  #128 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #128 (line in Coconut source)
                    _coconut_match_set_name_problem = _coconut.unmatched  #128 (line in Coconut source)
                    problem = _coconut.unmatched  #128 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #128 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #128 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #128 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, YamlException if TYPE_CHECKING or _coconut_type(YamlException) is _coconut_type else _coconut_checkable(YamlException)):  #128 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, YamlException, 'YamlException', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #128 (line in Coconut source)
                                _coconut_match_set_name_problem = _coconut_match_temp_5[0]  #128 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #128 (line in Coconut source)
                if _coconut_case_match_check_0:  #128 (line in Coconut source)
                    problem = _coconut_match_set_name_problem  #128 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #128 (line in Coconut source)
                return "YAML exception:\n" + problem  #128 (line in Coconut source)
        return "Unspecified YAML error"  #129 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #129 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #129 (line in Coconut source)

class MultipleDocuments(ParseException):  #132 (line in Coconut source)
    def __str__(self) -> str:  #133 (line in Coconut source)
        return "Multiple YAML documents encountered"  #133 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #133 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #133 (line in Coconut source)

class AesonException(ParseException):  #136 (line in Coconut source)
    """A document that's YAML, but not what was asked for."""  #137 (line in Coconut source)
    __match_args__ = ("message",)  #138 (line in Coconut source)

    def __init__(self, message: str) -> None:  #140 (line in Coconut source)
        super().__init__(message)  #141 (line in Coconut source)
        self.message = message  # NOQA (an exception's fields)  #142 (line in Coconut source)


    def __str__(self) -> str:  #144 (line in Coconut source)
        return "Aeson exception:\n" + self.message  #144 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #144 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #144 (line in Coconut source)

class OtherParseException(ParseException):  #147 (line in Coconut source)
    __match_args__ = ("reason",)  #148 (line in Coconut source)

    def __init__(self, reason: BaseException) -> None:  #150 (line in Coconut source)
        super().__init__(reason)  #151 (line in Coconut source)
        self.reason = reason  # NOQA (an exception's fields)  #152 (line in Coconut source)


    def __str__(self) -> str:  #154 (line in Coconut source)
        return (f"Generic parse exception:\n{type(self.reason).__name__}: {self.reason}")  #155 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #154 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #154 (line in Coconut source)

class NonStringKey(ParseException):  #159 (line in Coconut source)
    """A mapping whose key is a sequence or a mapping, which JSON can't have."""  #160 (line in Coconut source)
    __match_args__ = ("path",)  #161 (line in Coconut source)

    def __init__(self, path: _coconut.typing.Sequence[JSONPathElement]) -> None:  #163 (line in Coconut source)
        super().__init__(path)  #164 (line in Coconut source)
        self.path = path  # NOQA (an exception's fields)  #165 (line in Coconut source)


    @_coconut_tco  #167 (line in Coconut source)
    def __str__(self) -> str:  #167 (line in Coconut source)
        return _coconut_tail_call_of(formatError)(  #167 (line in Coconut source)
            self.path, "Non-string keys are not supported")  #168 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #167 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #167 (line in Coconut source)

class NonStringKeyAlias(ParseException):  #172 (line in Coconut source)
    __match_args__ = ("name", "value")  #173 (line in Coconut source)

    def __init__(self, name: AnchorName, value: Value) -> None:  #175 (line in Coconut source)
        super().__init__(name, value)  #176 (line in Coconut source)
        self.name = name  # NOQA (an exception's fields)  #177 (line in Coconut source)
        self.value = value  # NOQA (an exception's fields)  #178 (line in Coconut source)


    def __str__(  #180 (line in Coconut source)
        self  #181 (line in Coconut source)
        ) -> str:  #182 (line in Coconut source)
        return f"Non-string key alias:\n  Anchor name: {self.name}\n  Value: {show(self.value)}\n"  #182 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #180 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #180 (line in Coconut source)

class CyclicIncludes(ParseException):  #185 (line in Coconut source)
    def __str__(self) -> str:  #186 (line in Coconut source)
        return "Cyclic includes"  #186 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #186 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #186 (line in Coconut source)

class LoadSettingsException(ParseException):  #189 (line in Coconut source)
    __match_args__ = ("path", "reason")  #190 (line in Coconut source)

    def __init__(self, path: str, reason: ParseException) -> None:  #192 (line in Coconut source)
        super().__init__(path, reason)  #193 (line in Coconut source)
        self.path = path  # NOQA (an exception's fields)  #194 (line in Coconut source)
        self.reason = reason  # NOQA (an exception's fields)  #195 (line in Coconut source)


    def __str__(self) -> str:  #197 (line in Coconut source)
        return (f"Could not parse file as YAML: {self.path}\n{self.reason}")  #198 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #197 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #197 (line in Coconut source)

def prettyPrintParseException(exc: ParseException) -> str:  #202 (line in Coconut source)
    """
    prettyPrintParseException :: ParseException -> String
    -- which str does too
    """  #206 (line in Coconut source)
    return str(exc)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyPrintParseException)  #202 (line in Coconut source)


class DuplicateKey(_coconut.NamedTuple("DuplicateKey", [("path", '_coconut.typing.Sequence[JSONPathElement]')])):  #210 (line in Coconut source)
    """
    data Warning = DuplicateKey JSONPath
    -- a key that a mapping has more than once; the last one counts
    """  #214 (line in Coconut source)


    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('path',)  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        path: _coconut.typing.Sequence[JSONPathElement]  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #210 (line in Coconut source)

if TYPE_CHECKING:  #217 (line in Coconut source)
    Warning = _coconut.TypeAliasType("Warning", 'DuplicateKey')  # type: _coconut.typing.TypeAlias  #217 (line in Coconut source)
else:  #217 (line in Coconut source)
    Warning = _coconut_type_alias('Warning', 'DuplicateKey', _coconut.globals())  #217 (line in Coconut source)



# Decoding: a fold over the events, whose state has a frame for each
#  collection that isn't finished yet.


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  # a list whose last element is on the outside  #224 (line in Coconut source)
if TYPE_CHECKING:  # a list whose last element is on the outside  #224 (line in Coconut source)
    _Reversed = _coconut.TypeAliasType("_Reversed", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_0])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  # a list whose last element is on the outside  #224 (line in Coconut source)
else:  # a list whose last element is on the outside  #224 (line in Coconut source)
    _Reversed = _coconut_type_alias('_Reversed', '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_0])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  # a list whose last element is on the outside  #224 (line in Coconut source)



class _Items(_coconut.NamedTuple("_Items", [("anchor", 'Anchor'), ("items", '_Reversed[Value]'), ("count", 'int')])):  #227 (line in Coconut source)
    """A sequence so far."""  #228 (line in Coconut source)


    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ('anchor', 'items', 'count')  #227 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        anchor: Anchor  #227 (line in Coconut source)
        items: _Reversed[Value]  #227 (line in Coconut source)
        count: int  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anchor, items, count,) = _coconut.data_field_getters(3)  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anchor', 'items', 'count'))  #227 (line in Coconut source)

class _Pairs(_coconut.NamedTuple("_Pairs", [("anchor", 'Anchor'), ("pairs", '_Reversed[(_coconut.typing.Tuple[str, Value])]'), ("key", '_coconut.typing.Optional[str]')])):  #231 (line in Coconut source)
    """A mapping so far, and the key whose value comes next."""  #232 (line in Coconut source)


    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('anchor', 'pairs', 'key')  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        anchor: Anchor  #231 (line in Coconut source)
        pairs: _Reversed[(_coconut.typing.Tuple[str, Value])]  #231 (line in Coconut source)
        key: _coconut.typing.Optional[str]  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anchor, pairs, key,) = _coconut.data_field_getters(3)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anchor', 'pairs', 'key'))  #231 (line in Coconut source)

class _Decoding(_coconut.NamedTuple("_Decoding", [("frames", '_Reversed[_coconut.Union[_Items, _Pairs]]'), ("documents", '_Reversed[Value]'), ("anchors", 'frozendict[AnchorName, Value]'), ("warnings", 'T.Tuple[Warning, ...]')])):  #235 (line in Coconut source)
    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('frames', 'documents', 'anchors', 'warnings')  #235 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        frames: _Reversed[_coconut.Union[_Items, _Pairs]]  #235 (line in Coconut source)
        documents: _Reversed[Value]  #235 (line in Coconut source)
        anchors: frozendict[AnchorName, Value]  #235 (line in Coconut source)
        warnings: T.Tuple[Warning, ...]  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (frames, documents, anchors, warnings,) = _coconut.data_field_getters(4)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('frames', 'documents', 'anchors', 'warnings'))  #235 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #243 (line in Coconut source)

def _in_order(xs: _Reversed[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #243 (line in Coconut source)
    return list(unfold((lambda rest: None if rest is None else (rest[1], rest[0])), xs))[::-1]  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #243 (line in Coconut source)


def _path(frames: _Reversed[_coconut.Union[_Items, _Pairs]]) -> T.List[JSONPathElement]:  #247 (line in Coconut source)
    return [  #248 (line in Coconut source)
        Index(frame.count) if (_coconut.isinstance)(frame, _Items) else Key(("" if (__coconut_none_coalesce_0__ := frame.key) is None else __coconut_none_coalesce_0__))  #249 (line in Coconut source)
        for frame in _in_order(frames)]  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _decode_event(d: _Decoding, event: Event) -> _Decoding:  #254 (line in Coconut source)
    return _coconut_tail_call_of(_decoded)(d, event, d.frames)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_event)  #254 (line in Coconut source)


if TYPE_CHECKING:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    def _decoded(d: _Decoding, event: Event, frames: _Reversed[_coconut.Union[_Items, _Pairs]]) -> _Decoding:  #257 (line in Coconut source)
        """The state after an event."""  #257 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, EventAlias, 'EventAlias', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, EventMappingEnd, 'EventMappingEnd', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EventAlias, 'EventAlias', 1)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, EventSequenceStart, 'EventSequenceStart', 3)  # type: _coconut_matched_fields  #282 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, EventMappingStart, 'EventMappingStart', 3)  # type: _coconut_matched_fields  #285 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, EventSequenceEnd, 'EventSequenceEnd', 0)  # type: _coconut_matched_fields  #288 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EventStreamStart, 'EventStreamStart', 0)  # type: _coconut_matched_fields  #290 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, EventDocumentStart, 'EventDocumentStart', 0)  # type: _coconut_matched_fields  #290 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, EventDocumentEnd, 'EventDocumentEnd', 0)  # type: _coconut_matched_fields  #290 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, EventStreamEnd, 'EventStreamEnd', 0)  # type: _coconut_matched_fields  #290 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #261 (line in Coconut source)
        _coconut_case_item_0 = frames  #261 (line in Coconut source)
        if _coconut.isinstance(event, EventScalar) and _coconut.bool():  #261 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #261 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #261 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #261 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Pairs)  #261 (line in Coconut source)
            assert _coconut_case_item_1.key is None  #261 (line in Coconut source)
            _coconut_case_text_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventScalar)(event))[0]  #261 (line in Coconut source)
            _coconut_case_tag_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventScalar)(event))[1]  #261 (line in Coconut source)
            _coconut_case_style_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventScalar)(event))[2]  #261 (line in Coconut source)
            _coconut_case_anchor_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventScalar)(event))[3]  #261 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #261 (line in Coconut source)
            _coconut_case_outer_0 = _coconut_case_item_1.anchor  #261 (line in Coconut source)
            _coconut_case_pairs_0 = _coconut_case_item_1.pairs  #261 (line in Coconut source)
            return _named(d, _coconut_case_anchor_0, textToValue(_coconut_case_style_0, _coconut_case_tag_0, _coconut_case_text_0))._replace(  #262 (line in Coconut source)
                frames=(_coconut_case_rest_0, _Pairs(_coconut_case_outer_0, _coconut_case_pairs_0, _coconut_case_text_0)))  #263 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #265 (line in Coconut source)
        _coconut_case_item_2 = frames  #265 (line in Coconut source)
        if _coconut.isinstance(event, EventAlias) and _coconut.bool():  #265 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #265 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #265 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #265 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _Pairs)  #265 (line in Coconut source)
            assert _coconut_case_item_3.key is None  #265 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventAlias)(event))[0]  #265 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #265 (line in Coconut source)
            _coconut_case_outer_1 = _coconut_case_item_3.anchor  #265 (line in Coconut source)
            _coconut_case_pairs_1 = _coconut_case_item_3.pairs  #265 (line in Coconut source)
            return d._replace(  #266 (line in Coconut source)
                frames=(_coconut_case_rest_1, _Pairs(_coconut_case_outer_1, _coconut_case_pairs_1, _alias_key(_coconut_case_name_0, _aliased(d, _coconut_case_name_0)))))  #267 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(EventMappingEnd, _coconut.typing.cast(EventMappingEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #269 (line in Coconut source)
        _coconut_case_item_4 = frames  #269 (line in Coconut source)
        if _coconut.is_instance(event, _coconut_case_instance_0) and _coconut.bool():  #269 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #269 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #269 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #269 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _Pairs)  #269 (line in Coconut source)
            assert _coconut_case_item_5.key is None  #269 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #269 (line in Coconut source)
            _coconut_case_anchor_1 = _coconut_case_item_5.anchor  #269 (line in Coconut source)
            _coconut_case_pairs_2 = _coconut_case_item_5.pairs  #269 (line in Coconut source)
            fields, repeated = _object(_in_order(_coconut_case_pairs_2))  #270 (line in Coconut source)
            again = tuple((DuplicateKey([*_path(_coconut_case_rest_2), Key(key)]) for key in repeated))  #271 (line in Coconut source)
            return _with_value(  #272 (line in Coconut source)
                d._replace(frames=_coconut_case_rest_2, warnings=d.warnings + again), _coconut_case_anchor_1, Object(fields))  #273 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #275 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2 and _coconut.bool():  #275 (line in Coconut source)
            _coconut_case_item_6 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #275 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _Pairs)  #275 (line in Coconut source)
            assert _coconut_case_item_6.key is None  #275 (line in Coconut source)
            _coconut_case_rest_3 = frames[0]  # pyright: ignore[reportGeneralTypeIssues]  #275 (line in Coconut source)
            raise NonStringKey(_path(_coconut_case_rest_3))  #276 (line in Coconut source)
        # where a value does
        if _coconut.isinstance(event, EventScalar):  #278 (line in Coconut source)
            _coconut_case_text_1 = _coconut.data_fields_tuple(_coconut.fields_of(EventScalar)(event))[0]  #278 (line in Coconut source)
            _coconut_case_tag_1 = _coconut.data_fields_tuple(_coconut.fields_of(EventScalar)(event))[1]  #278 (line in Coconut source)
            _coconut_case_style_1 = _coconut.data_fields_tuple(_coconut.fields_of(EventScalar)(event))[2]  #278 (line in Coconut source)
            _coconut_case_anchor_2 = _coconut.data_fields_tuple(_coconut.fields_of(EventScalar)(event))[3]  #278 (line in Coconut source)
            return _with_value(  #278 (line in Coconut source)
                d, _coconut_case_anchor_2, textToValue(_coconut_case_style_1, _coconut_case_tag_1, _coconut_case_text_1))  #279 (line in Coconut source)
        if _coconut.isinstance(event, EventAlias):  #281 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(EventAlias)(event))[0]  #281 (line in Coconut source)
            return _with_value(d, nothing, _aliased(d, _coconut_case_name_1))  #281 (line in Coconut source)
        if _coconut.isinstance(event, EventSequenceStart):  #282 (line in Coconut source)
            _coconut_case_frames_0 = _coconut_sentinel  #282 (line in Coconut source)
            _coconut_case_anchor_3 = _coconut.data_fields_tuple(_coconut.fields_of(EventSequenceStart)(event))[2]  #282 (line in Coconut source)
            return d._replace(  #282 (line in Coconut source)
                frames=(_coconut_case_frames_0, _Items(_coconut_case_anchor_3, None, 0)))  #283 (line in Coconut source)
        if _coconut.isinstance(event, EventMappingStart):  #285 (line in Coconut source)
            _coconut_case_frames_1 = _coconut_sentinel  #285 (line in Coconut source)
            _coconut_case_anchor_4 = _coconut.data_fields_tuple(_coconut.fields_of(EventMappingStart)(event))[2]  #285 (line in Coconut source)
            return d._replace(  #285 (line in Coconut source)
                frames=(_coconut_case_frames_1, _Pairs(_coconut_case_anchor_4, None, None)))  #286 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(EventSequenceEnd, _coconut.typing.cast(EventSequenceEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #288 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #288 (line in Coconut source)
        _coconut_case_item_7 = frames  #288 (line in Coconut source)
        if _coconut.is_instance(event, _coconut_case_instance_1) and _coconut.bool():  #288 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #288 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #288 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #288 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _Items)  #288 (line in Coconut source)
            _coconut_case_rest_4 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #288 (line in Coconut source)
            _coconut_case_anchor_5 = _coconut_case_item_8.anchor  #288 (line in Coconut source)
            items = _coconut_case_item_8.items  #288 (line in Coconut source)
            return _with_value(d._replace(frames=_coconut_case_rest_4), _coconut_case_anchor_5, Array(tuple(_in_order(items))))  #289 (line in Coconut source)
        _coconut_case_item_9 = event  #290 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(EventStreamStart, _coconut.typing.cast(EventStreamStart, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #290 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(EventDocumentStart, _coconut.typing.cast(EventDocumentStart, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #290 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(EventDocumentEnd, _coconut.typing.cast(EventDocumentEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #290 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(EventStreamEnd, _coconut.typing.cast(EventStreamEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #290 (line in Coconut source)
        if frames is None and _coconut.bool():  #290 (line in Coconut source)
            assert (_coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_2) or _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_3) or _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_4) or _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_5))  #290 (line in Coconut source)
            return d  #290 (line in Coconut source)
        _coconut_case_event_0 = _coconut_sentinel  #295 (line in Coconut source)
        raise UnexpectedEvent(Just(_coconut_case_event_0), nothing)  #296 (line in Coconut source)


else:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    @_coconut_match_params('0 d, event, frames', {"d": '_Decoding', "event": 'Event', "frames": '_Reversed[_coconut.Union[_Items, _Pairs]]', "return": '_Decoding'})  #257 (line in Coconut source)
    def _decoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)
        """The state after an event."""  #257 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #257 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #257 (line in Coconut source)
        if not TYPE_CHECKING:  #257 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_7 = _coconut_sentinel  #257 (line in Coconut source)
        # where a key comes next
        if not _coconut_match_check_0:  #261 (line in Coconut source)
            if not TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], EventScalar if TYPE_CHECKING or _coconut_type(EventScalar) is _coconut_type else _coconut_checkable(EventScalar))) if _coconut_match_args_len == 3 else False  #261 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #261 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #261 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #261 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #261 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2]  #261 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, EventScalar if TYPE_CHECKING or _coconut_type(EventScalar) is _coconut_type else _coconut_checkable(EventScalar)))) and ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2):  #261 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_8, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_9[0]  #261 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[1]  #261 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut.isinstance(_coconut_match_temp_10, _Pairs)):  #261 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_6[0]  #261 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_6[1]  #261 (line in Coconut source)
                            _coconut_match_set_name_style = _coconut_match_temp_6[2]  #261 (line in Coconut source)
                            _coconut_match_set_name_anchor = _coconut_match_temp_6[3]  #261 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Pairs and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, _Pairs, '_Pairs', 3)  #261 (line in Coconut source)
                            if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_11[2] is None):  #261 (line in Coconut source)
                                _coconut_match_set_name_outer = _coconut_match_temp_11[0]  #261 (line in Coconut source)
                                _coconut_match_set_name_pairs = _coconut_match_temp_11[1]  #261 (line in Coconut source)
                                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                                    _coconut_match_check_0 = True  #261 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #261 (line in Coconut source)
                            _coconut_match_check_0 = None  #261 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, EventScalar, 'EventScalar', 4, ())  #261 (line in Coconut source)
                if _coconut_match_check_0:  #261 (line in Coconut source)
                    d = _coconut_match_set_name_d  #261 (line in Coconut source)
                    text = _coconut_match_set_name_text  #261 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #261 (line in Coconut source)
                    style = _coconut_match_set_name_style  #261 (line in Coconut source)
                    anchor = _coconut_match_set_name_anchor  #261 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #261 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #261 (line in Coconut source)
                    pairs = _coconut_match_set_name_pairs  #261 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #261 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(d, EventScalar(text, tag, style, anchor), (rest, _Pairs(outer, pairs, None)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #261 (line in Coconut source)

                    return _coconut_tail_call_of(_named(d, anchor, textToValue(style, tag, text))._replace)(  #262 (line in Coconut source)
                        frames=(rest, _Pairs(outer, pairs, text)))  #263 (line in Coconut source)

        if not _coconut_match_check_0:  #265 (line in Coconut source)
            if not TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[1], EventAlias if TYPE_CHECKING or _coconut_type(EventAlias) is _coconut_type else _coconut_checkable(EventAlias))) if _coconut_match_args_len == 3 else False  #265 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #265 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #265 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #265 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2]  #265 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, EventAlias if TYPE_CHECKING or _coconut_type(EventAlias) is _coconut_type else _coconut_checkable(EventAlias)))) and ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #265 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_12, EventAlias, 'EventAlias', 1)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_13[0]  #265 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[1]  #265 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut.isinstance(_coconut_match_temp_14, _Pairs)):  #265 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_7[0]  #265 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Pairs and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_data_fields(_coconut_match_temp_14, _Pairs, '_Pairs', 3)  #265 (line in Coconut source)
                            if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_15[2] is None):  #265 (line in Coconut source)
                                _coconut_match_set_name_outer = _coconut_match_temp_15[0]  #265 (line in Coconut source)
                                _coconut_match_set_name_pairs = _coconut_match_temp_15[1]  #265 (line in Coconut source)
                                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                                    _coconut_match_check_0 = True  #265 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #265 (line in Coconut source)
                            _coconut_match_check_0 = None  #265 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, EventAlias, 'EventAlias', 1, ())  #265 (line in Coconut source)
                if _coconut_match_check_0:  #265 (line in Coconut source)
                    d = _coconut_match_set_name_d  #265 (line in Coconut source)
                    name = _coconut_match_set_name_name  #265 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #265 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #265 (line in Coconut source)
                    pairs = _coconut_match_set_name_pairs  #265 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #265 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(d, EventAlias(name), (rest, _Pairs(outer, pairs, None)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #265 (line in Coconut source)

                    return _coconut_tail_call_of(d._replace)(  #266 (line in Coconut source)
                        frames=(rest, _Pairs(outer, pairs, _alias_key(name, _aliased(d, name)))))  #267 (line in Coconut source)

        if not _coconut_match_check_0:  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #269 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #269 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_16, EventMappingEnd if TYPE_CHECKING or _coconut_type(EventMappingEnd) is _coconut_type else _coconut_checkable(EventMappingEnd))) and ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #269 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, EventMappingEnd, 'EventMappingEnd', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_17[0]  #269 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17[1]  #269 (line in Coconut source)
                    if (_coconut_match_temp_18 is not None) and (_coconut.isinstance(_coconut_match_temp_19, _Pairs)):  #269 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Pairs and _coconut.len(_coconut_match_temp_19) == 3 else _coconut_match_data_fields(_coconut_match_temp_19, _Pairs, '_Pairs', 3)  #269 (line in Coconut source)
                        if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_20[2] is None):  #269 (line in Coconut source)
                            _coconut_match_set_name_anchor = _coconut_match_temp_20[0]  #269 (line in Coconut source)
                            _coconut_match_set_name_pairs = _coconut_match_temp_20[1]  #269 (line in Coconut source)
                            if not _coconut_match_kwargs:  #269 (line in Coconut source)
                                _coconut_match_check_0 = True  #269 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #269 (line in Coconut source)
                        _coconut_match_check_0 = None  #269 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, EventMappingEnd, 'EventMappingEnd', 0, ())  #269 (line in Coconut source)
            if _coconut_match_check_0:  #269 (line in Coconut source)
                d = _coconut_match_set_name_d  #269 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #269 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #269 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #269 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #269 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(d, EventMappingEnd(), (rest, _Pairs(anchor, pairs, None)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #269 (line in Coconut source)

                fields, repeated = _object(_in_order(pairs))  #270 (line in Coconut source)
                again = tuple((DuplicateKey([*_path(rest), Key(key)]) for key in repeated))  #271 (line in Coconut source)
                return _coconut_tail_call_of(_with_value)(  #272 (line in Coconut source)
                    d._replace(frames=rest, warnings=d.warnings + again), anchor, Object(fields))  #273 (line in Coconut source)

        if not _coconut_match_check_0:  #275 (line in Coconut source)
            if _coconut_match_args_len == 3:  #275 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #275 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2):  #275 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_21[0]  #275 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21[1]  #275 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, _Pairs):  #275 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Pairs and _coconut.len(_coconut_match_temp_22) == 3 else _coconut_match_data_fields(_coconut_match_temp_22, _Pairs, '_Pairs', 3)  #275 (line in Coconut source)
                        if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_23[2] is None):  #275 (line in Coconut source)
                            if not _coconut_match_kwargs:  #275 (line in Coconut source)
                                _coconut_match_check_0 = True  #275 (line in Coconut source)
            if _coconut_match_check_0:  #275 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #275 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #275 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, (rest, _Pairs(_, _, None)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #275 (line in Coconut source)

                raise NonStringKey(_path(rest))  #276 (line in Coconut source)


        if not _coconut_match_check_0:  #278 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #278 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #278 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #278 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #278 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, EventScalar if TYPE_CHECKING or _coconut_type(EventScalar) is _coconut_type else _coconut_checkable(EventScalar))):  #278 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, EventScalar, 'EventScalar', 4) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_24 else _coconut_match_temp_24  # type: _coconut_matched_fields  #278 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #278 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_25[0]  #278 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_25[1]  #278 (line in Coconut source)
                            _coconut_match_set_name_style = _coconut_match_temp_25[2]  #278 (line in Coconut source)
                            _coconut_match_set_name_anchor = _coconut_match_temp_25[3]  #278 (line in Coconut source)
                            if not _coconut_match_kwargs:  #278 (line in Coconut source)
                                _coconut_match_check_0 = True  #278 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #278 (line in Coconut source)
                            _coconut_match_check_0 = None  #278 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_24, EventScalar, 'EventScalar', 4, ())  #278 (line in Coconut source)
                if _coconut_match_check_0:  #278 (line in Coconut source)
                    d = _coconut_match_set_name_d  #278 (line in Coconut source)
                    text = _coconut_match_set_name_text  #278 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #278 (line in Coconut source)
                    style = _coconut_match_set_name_style  #278 (line in Coconut source)
                    anchor = _coconut_match_set_name_anchor  #278 (line in Coconut source)

                    return _coconut_tail_call_of(_with_value)(  #278 (line in Coconut source)
                        d, anchor, textToValue(style, tag, text))  #279 (line in Coconut source)

        if not _coconut_match_check_0:  #281 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #281 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #281 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #281 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #281 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, EventAlias if TYPE_CHECKING or _coconut_type(EventAlias) is _coconut_type else _coconut_checkable(EventAlias))):  #281 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, EventAlias, 'EventAlias', 1) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_26 else _coconut_match_temp_26  # type: _coconut_matched_fields  #281 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #281 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_27[0]  #281 (line in Coconut source)
                            if not _coconut_match_kwargs:  #281 (line in Coconut source)
                                _coconut_match_check_0 = True  #281 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #281 (line in Coconut source)
                            _coconut_match_check_0 = None  #281 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_26, EventAlias, 'EventAlias', 1, ())  #281 (line in Coconut source)
                if _coconut_match_check_0:  #281 (line in Coconut source)
                    d = _coconut_match_set_name_d  #281 (line in Coconut source)
                    name = _coconut_match_set_name_name  #281 (line in Coconut source)

                    return _coconut_tail_call_of(_with_value)(d, nothing, _aliased(d, name))  #281 (line in Coconut source)

        if not _coconut_match_check_0:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("frames" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #282 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #282 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("frames")  #282 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, EventSequenceStart if TYPE_CHECKING or _coconut_type(EventSequenceStart) is _coconut_type else _coconut_checkable(EventSequenceStart)):  #282 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, EventSequenceStart, 'EventSequenceStart', 3)  # type: _coconut_matched_fields  #282 (line in Coconut source)
                    _coconut_match_set_name_frames = _coconut_match_temp_29  #282 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #282 (line in Coconut source)
                        _coconut_match_set_name_anchor = _coconut_match_temp_30[2]  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_0 = True  #282 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #282 (line in Coconut source)
                        _coconut_match_check_0 = None  #282 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_28, EventSequenceStart, 'EventSequenceStart', 3, ())  #282 (line in Coconut source)
            if _coconut_match_check_0:  #282 (line in Coconut source)
                d = _coconut_match_set_name_d  #282 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #282 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #282 (line in Coconut source)

                return _coconut_tail_call_of(d._replace)(  #282 (line in Coconut source)
                    frames=(frames, _Items(anchor, None, 0)))  #283 (line in Coconut source)

        if not _coconut_match_check_0:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("frames" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #285 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #285 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("frames")  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, EventMappingStart if TYPE_CHECKING or _coconut_type(EventMappingStart) is _coconut_type else _coconut_checkable(EventMappingStart)):  #285 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, EventMappingStart, 'EventMappingStart', 3)  # type: _coconut_matched_fields  #285 (line in Coconut source)
                    _coconut_match_set_name_frames = _coconut_match_temp_32  #285 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #285 (line in Coconut source)
                        _coconut_match_set_name_anchor = _coconut_match_temp_33[2]  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_0 = True  #285 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #285 (line in Coconut source)
                        _coconut_match_check_0 = None  #285 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_31, EventMappingStart, 'EventMappingStart', 3, ())  #285 (line in Coconut source)
            if _coconut_match_check_0:  #285 (line in Coconut source)
                d = _coconut_match_set_name_d  #285 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #285 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #285 (line in Coconut source)

                return _coconut_tail_call_of(d._replace)(  #285 (line in Coconut source)
                    frames=(frames, _Pairs(anchor, None, None)))  #286 (line in Coconut source)

        if not _coconut_match_check_0:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #288 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #288 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #288 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #288 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_34, EventSequenceEnd if TYPE_CHECKING or _coconut_type(EventSequenceEnd) is _coconut_type else _coconut_checkable(EventSequenceEnd))) and ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 2):  #288 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, EventSequenceEnd, 'EventSequenceEnd', 0)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_35[0]  #288 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_35[1]  #288 (line in Coconut source)
                    if (_coconut_match_temp_36 is not None) and (_coconut.isinstance(_coconut_match_temp_37, _Items)):  #288 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is _Items and _coconut.len(_coconut_match_temp_37) == 3 else _coconut_match_data_fields(_coconut_match_temp_37, _Items, '_Items', 3)  #288 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #288 (line in Coconut source)
                            _coconut_match_set_name_anchor = _coconut_match_temp_38[0]  #288 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_38[1]  #288 (line in Coconut source)
                            if not _coconut_match_kwargs:  #288 (line in Coconut source)
                                _coconut_match_check_0 = True  #288 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #288 (line in Coconut source)
                        _coconut_match_check_0 = None  #288 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_34, EventSequenceEnd, 'EventSequenceEnd', 0, ())  #288 (line in Coconut source)
            if _coconut_match_check_0:  #288 (line in Coconut source)
                d = _coconut_match_set_name_d  #288 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #288 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #288 (line in Coconut source)
                items = _coconut_match_set_name_items  #288 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #288 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(d, EventSequenceEnd(), (rest, _Items(anchor, items, _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #288 (line in Coconut source)

                return _coconut_tail_call_of(_with_value)(d._replace(frames=rest), anchor, Array(tuple(_in_order(items))))  #289 (line in Coconut source)

        if not _coconut_match_check_0:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #290 (line in Coconut source)
                if _coconut_match_args[2] is None:  #290 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #290 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #290 (line in Coconut source)
                    if not _coconut_match_kwargs:  #290 (line in Coconut source)
                        _coconut_match_check_0 = True  #290 (line in Coconut source)
            if _coconut_match_check_0:  #290 (line in Coconut source)
                _coconut_match_check_0 = False  #290 (line in Coconut source)
                if not _coconut_match_check_0:  #290 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39,  #290 (line in Coconut source)
                        EventStreamStart if TYPE_CHECKING or _coconut_type(EventStreamStart) is _coconut_type else _coconut_checkable(EventStreamStart)):  #292 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, EventStreamStart, 'EventStreamStart', 0)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #290 (line in Coconut source)
                            _coconut_match_check_0 = True  #290 (line in Coconut source)

                if not _coconut_match_check_0:  #290 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_39  #290 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, EventDocumentStart if TYPE_CHECKING or _coconut_type(EventDocumentStart) is _coconut_type else _coconut_checkable(EventDocumentStart)):  #290 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, EventDocumentStart, 'EventDocumentStart', 0)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #290 (line in Coconut source)
                            _coconut_match_check_0 = True  #290 (line in Coconut source)

                if not _coconut_match_check_0:  #290 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_39  #290 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, EventDocumentEnd if TYPE_CHECKING or _coconut_type(EventDocumentEnd) is _coconut_type else _coconut_checkable(EventDocumentEnd)):  #290 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, EventDocumentEnd, 'EventDocumentEnd', 0)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #290 (line in Coconut source)
                            _coconut_match_check_0 = True  #290 (line in Coconut source)

                if not _coconut_match_check_0:  #290 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_39  #290 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, EventStreamEnd if TYPE_CHECKING or _coconut_type(EventStreamEnd) is _coconut_type else _coconut_checkable(EventStreamEnd)):  #290 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, EventStreamEnd, 'EventStreamEnd', 0)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #290 (line in Coconut source)
                            _coconut_match_check_0 = True  #290 (line in Coconut source)

            if _coconut_match_check_0:  #290 (line in Coconut source)
                d = _coconut_match_set_name_d  #290 (line in Coconut source)

                return d  #294 (line in Coconut source)

        if not _coconut_match_check_0:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #295 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("event" not in _coconut_match_kwargs):  #295 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_args[1]  #295 (line in Coconut source)
                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                    _coconut_match_check_0 = True  #295 (line in Coconut source)
            if _coconut_match_check_0:  #295 (line in Coconut source)
                event = _coconut_match_set_name_event  #295 (line in Coconut source)

                raise UnexpectedEvent(Just(event), nothing)  #296 (line in Coconut source)



        if not _coconut_match_check_0:  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decoded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #257 (line in Coconut source)




if TYPE_CHECKING:  #299 (line in Coconut source)
    def _alias_key(name: AnchorName, value: Value) -> str:  #299 (line in Coconut source)
        """The key that an alias stands for."""  #299 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        if _coconut.isinstance(value, String):  #302 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(String)(value))[0]  #302 (line in Coconut source)
            return text  #302 (line in Coconut source)
        raise NonStringKeyAlias(name, value)  #304 (line in Coconut source)


else:  #299 (line in Coconut source)
    @_coconut_match_params('0 name, value', {"name": 'AnchorName', "value": 'Value', "return": 'str'})  #299 (line in Coconut source)
    def _alias_key(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)
        """The key that an alias stands for."""  #299 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        if not _coconut_match_check_1:  #302 (line in Coconut source)
            if _coconut_match_args_len == 2:  #302 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1]  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #302 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, String, 'String', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #302 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_48[0]  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_1 = True  #302 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #302 (line in Coconut source)
                        _coconut_match_check_1 = None  #302 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_47, String, 'String', 1, ())  #302 (line in Coconut source)
            if _coconut_match_check_1:  #302 (line in Coconut source)
                text = _coconut_match_set_name_text  #302 (line in Coconut source)

                return text  #302 (line in Coconut source)

        if not _coconut_match_check_1:  #303 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #303 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #303 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_49  #303 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_50  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_1 = True  #303 (line in Coconut source)
            if _coconut_match_check_1:  #303 (line in Coconut source)
                name = _coconut_match_set_name_name  #303 (line in Coconut source)
                value = _coconut_match_set_name_value  #303 (line in Coconut source)

                raise NonStringKeyAlias(name, value)  #304 (line in Coconut source)



        if not _coconut_match_check_1:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alias_key', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #299 (line in Coconut source)




def _aliased(d: _Decoding, name: AnchorName) -> Value:  #307 (line in Coconut source)
    if name not in d.anchors:  #308 (line in Coconut source)
        raise UnknownAlias(name)  #309 (line in Coconut source)
    return d.anchors[name]  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_aliased)  #307 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def _named(d: _Decoding, anchor: Anchor, value: Value) -> _Decoding:  #313 (line in Coconut source)
    if (isinstance)(anchor, Just):  #314 (line in Coconut source)
        return _coconut_tail_call_of(d._replace)(anchors=d.anchors | {anchor.x: value})  #314 (line in Coconut source)
    return d  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #313 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def _with_value(d: _Decoding, anchor: Anchor, value: Value) -> _Decoding:  #317 (line in Coconut source)
    """Adds a value to the innermost collection, or to the documents."""  #318 (line in Coconut source)
    return _coconut_tail_call_of(_inside)(_named(d, anchor, value), d.frames, value)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_value)  #317 (line in Coconut source)


if TYPE_CHECKING:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    def _inside(d: _Decoding, frames: _Reversed[_coconut.Union[_Items, _Pairs]], value: Value) -> _Decoding:  #322 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #324 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2 and _coconut.bool():  #324 (line in Coconut source)
            _coconut_case_item_10 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #324 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _Items)  #324 (line in Coconut source)
            _coconut_case_rest_5 = frames[0]  # pyright: ignore[reportGeneralTypeIssues]  #324 (line in Coconut source)
            _coconut_case_anchor_6 = _coconut_case_item_10.anchor  #324 (line in Coconut source)
            items = _coconut_case_item_10.items  #324 (line in Coconut source)
            n = _coconut_case_item_10.count  #324 (line in Coconut source)
            return d._replace(frames=(_coconut_case_rest_5, _Items(_coconut_case_anchor_6, (items, value), n + 1)))  #325 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((frames,)))  #326 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2 and _coconut.bool():  #326 (line in Coconut source)
            _coconut_case_item_11 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #326 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _Pairs)  #326 (line in Coconut source)
            _coconut_case_rest_6 = frames[0]  # pyright: ignore[reportGeneralTypeIssues]  #326 (line in Coconut source)
            _coconut_case_anchor_7 = _coconut_case_item_11.anchor  #326 (line in Coconut source)
            pairs = _coconut_case_item_11.pairs  #326 (line in Coconut source)
            key = _coconut_case_item_11.key  #326 (line in Coconut source)
            return d._replace(frames=(_coconut_case_rest_6, _Pairs(_coconut_case_anchor_7, (pairs, (("" if key is None else key), value)), None)))  #327 (line in Coconut source)
        return d._replace(documents=(d.documents, value))  #328 (line in Coconut source)


else:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    @_coconut_match_params('2 d, frames, value', {"d": '_Decoding', "frames": '_Reversed[_coconut.Union[_Items, _Pairs]]', "value": 'Value', "return": '_Decoding'})  #322 (line in Coconut source)
    def _inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #322 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #322 (line in Coconut source)
        if not _coconut_match_check_2:  #324 (line in Coconut source)
            if not TYPE_CHECKING:  #324 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #324 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 2:  #324 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #324 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #324 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #324 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[1]  #324 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #324 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_51, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_51) == 2):  #324 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_51[0]  #324 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_51[1]  #324 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_52  #324 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_53, _Items):  #324 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is _Items and _coconut.len(_coconut_match_temp_53) == 3 else _coconut_match_data_fields(_coconut_match_temp_53, _Items, '_Items', 3)  #324 (line in Coconut source)
                            if _coconut_match_temp_54 is not None:  #324 (line in Coconut source)
                                _coconut_match_set_name_anchor = _coconut_match_temp_54[0]  #324 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_54[1]  #324 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_54[2]  #324 (line in Coconut source)
                                if not _coconut_match_kwargs:  #324 (line in Coconut source)
                                    _coconut_match_check_2 = True  #324 (line in Coconut source)
                if _coconut_match_check_2:  #324 (line in Coconut source)
                    d = _coconut_match_set_name_d  #324 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #324 (line in Coconut source)
                    anchor = _coconut_match_set_name_anchor  #324 (line in Coconut source)
                    items = _coconut_match_set_name_items  #324 (line in Coconut source)
                    n = _coconut_match_set_name_n  #324 (line in Coconut source)
                    value = _coconut_match_set_name_value  #324 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)):  #324 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(d, (rest, _Items(anchor, items, n)), value)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #324 (line in Coconut source)

                    return _coconut_tail_call_of(d._replace)(frames=(rest, _Items(anchor, (items, value), n + 1)))  #325 (line in Coconut source)

        if not _coconut_match_check_2:  #326 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 2:  #326 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #326 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #326 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #326 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[1]  #326 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #326 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_55, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_55) == 2):  #326 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_55[0]  #326 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_55[1]  #326 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_56  #326 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_57, _Pairs):  #326 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is _Pairs and _coconut.len(_coconut_match_temp_57) == 3 else _coconut_match_data_fields(_coconut_match_temp_57, _Pairs, '_Pairs', 3)  #326 (line in Coconut source)
                            if _coconut_match_temp_58 is not None:  #326 (line in Coconut source)
                                _coconut_match_set_name_anchor = _coconut_match_temp_58[0]  #326 (line in Coconut source)
                                _coconut_match_set_name_pairs = _coconut_match_temp_58[1]  #326 (line in Coconut source)
                                _coconut_match_set_name_key = _coconut_match_temp_58[2]  #326 (line in Coconut source)
                                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                                    _coconut_match_check_2 = True  #326 (line in Coconut source)
                if _coconut_match_check_2:  #326 (line in Coconut source)
                    d = _coconut_match_set_name_d  #326 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #326 (line in Coconut source)
                    anchor = _coconut_match_set_name_anchor  #326 (line in Coconut source)
                    pairs = _coconut_match_set_name_pairs  #326 (line in Coconut source)
                    key = _coconut_match_set_name_key  #326 (line in Coconut source)
                    value = _coconut_match_set_name_value  #326 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #326 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(d, (rest, _Pairs(anchor, pairs, key)), value)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #326 (line in Coconut source)

                    return _coconut_tail_call_of(d._replace)(frames=(rest, _Pairs(anchor, (pairs, (("" if key is None else key), value)), None)))  #327 (line in Coconut source)

        if not _coconut_match_check_2:  #328 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #328 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #328 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #328 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_59  #328 (line in Coconut source)
                if not _coconut_match_kwargs:  #328 (line in Coconut source)
                    _coconut_match_check_2 = True  #328 (line in Coconut source)
            if _coconut_match_check_2:  #328 (line in Coconut source)
                d = _coconut_match_set_name_d  #328 (line in Coconut source)
                value = _coconut_match_set_name_value  #328 (line in Coconut source)

                return _coconut_tail_call_of(d._replace)(documents=(d.documents, value))  #328 (line in Coconut source)



        if _coconut_match_check_2 is False:  #322 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inside', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)




def _object(pairs: T.List[(_coconut.typing.Tuple[str, Value])]) -> (_coconut.typing.Tuple[frozendict[str, Value], T.List[str]]):  #331 (line in Coconut source)
    """The fields that a mapping has, and the keys that it repeats."""  #332 (line in Coconut source)
    fields = frozendict(pairs)  #333 (line in Coconut source)
    if len(fields) == len(pairs) and "<<" not in fields:  #334 (line in Coconut source)
        return fields, []  #335 (line in Coconut source)
    start: (_coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]]) = (  #336 (line in Coconut source)
        frozendict(), frozenset(), [])  #337 (line in Coconut source)
    merged, _, repeated = reduce(_with_pair, pairs, start)  #339 (line in Coconut source)
    return merged, repeated  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_object)  #331 (line in Coconut source)


if TYPE_CHECKING:  #343 (line in Coconut source)
    @_coconut_tco  #343 (line in Coconut source)
    def _with_pair(state: (_coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]]), pair: (_coconut.typing.Tuple[str, Value])) -> (_coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]]):  #343 (line in Coconut source)
        """
    Adds a field, where <<: *other adds the ones of another mapping that
    aren't here already, and that can be replaced later.
    """  #343 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #343 (line in Coconut source)
            if _coconut.isinstance(state, _coconut.tuple) and _coconut.len(state) == 3:  #343 (line in Coconut source)
                if _coconut.isinstance(pair, _coconut.tuple) and _coconut.len(pair) == 2:  #343 (line in Coconut source)
                    pass  #343 (line in Coconut source)
                else:  #343 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(pair, pair if not _coconut.isinstance(pair, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #343 (line in Coconut source)
            else:  #343 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(state, state if not _coconut.isinstance(state, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #343 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #352 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #353 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #352 (line in Coconut source)
        _coconut_case_item_12 = state  #352 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pair,)))  #352 (line in Coconut source)
        _coconut_case_item_13 = pair  #352 (line in Coconut source)
        if _coconut.bool():  #352 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence)  #352 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 3  #352 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence)  #352 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 2  #352 (line in Coconut source)
            _coconut_case_item_14 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #352 (line in Coconut source)
            assert _coconut_case_item_14 == "<<"  #352 (line in Coconut source)
            _coconut_case_item_15 = _coconut_case_item_13[1]  # pyright: ignore[reportGeneralTypeIssues]  #352 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, Object)  #352 (line in Coconut source)
            _coconut_case_fields_15 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #352 (line in Coconut source)
            _coconut_case_repeated_0 = _coconut_case_item_12[2]  # pyright: ignore[reportGeneralTypeIssues]  #352 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(Object)(_coconut_case_item_15))[0]  #352 (line in Coconut source)
            return _merge(_coconut_case_fields_15, items, _coconut_case_repeated_0)  #352 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #353 (line in Coconut source)
        _coconut_case_item_16 = state  #353 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pair,)))  #353 (line in Coconut source)
        _coconut_case_item_17 = pair  #353 (line in Coconut source)
        if _coconut.bool():  #353 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #353 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 3  #353 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #353 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 2  #353 (line in Coconut source)
            _coconut_case_item_18 = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #353 (line in Coconut source)
            assert _coconut_case_item_18 == "<<"  #353 (line in Coconut source)
            _coconut_case_item_19 = _coconut_case_item_17[1]  # pyright: ignore[reportGeneralTypeIssues]  #353 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, Array)  #353 (line in Coconut source)
            _coconut_case_fields_16 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #353 (line in Coconut source)
            _coconut_case_repeated_1 = _coconut_case_item_16[2]  # pyright: ignore[reportGeneralTypeIssues]  #353 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(_coconut_case_item_19))[0]  #353 (line in Coconut source)
            others = [elem.items for elem in elems if (isinstance)(elem, Object)]  #354 (line in Coconut source)
            nothing_yet: T.Mapping[str, Value] = {}  #355 (line in Coconut source)
            return _merge(_coconut_case_fields_16, reduce((lambda xs, ys: {**ys, **xs}), others, nothing_yet), _coconut_case_repeated_1)  #356 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #357 (line in Coconut source)
        _coconut_case_item_20 = state  #357 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pair,)))  #357 (line in Coconut source)
        _coconut_case_item_21 = pair  #357 (line in Coconut source)
        if _coconut.bool():  #357 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, _coconut.abc.Sequence)  #357 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_20) == 3  #357 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #357 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 2  #357 (line in Coconut source)
            _coconut_case_fields_17 = _coconut_case_item_20[0]  # pyright: ignore[reportGeneralTypeIssues]  #357 (line in Coconut source)
            from_others = _coconut_case_item_20[1]  # pyright: ignore[reportGeneralTypeIssues]  #357 (line in Coconut source)
            _coconut_case_repeated_2 = _coconut_case_item_20[2]  # pyright: ignore[reportGeneralTypeIssues]  #357 (line in Coconut source)
            key = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #357 (line in Coconut source)
            value = _coconut_case_item_21[1]  # pyright: ignore[reportGeneralTypeIssues]  #357 (line in Coconut source)
            twice = [key,] if key in _coconut_case_fields_17 and key not in from_others else []  #358 (line in Coconut source)
            return (_coconut_case_fields_17 | {key: value}, from_others - {key}, _coconut_case_repeated_2 + twice)  #359 (line in Coconut source)


        raise _coconut.NotImplementedError  #343 (line in Coconut source)
else:  #343 (line in Coconut source)
    @_coconut_tco  #343 (line in Coconut source)
    @_coconut_match_params('2 state, pair', {"state": '(_coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]])', "pair": '(_coconut.typing.Tuple[str, Value])', "return": '(_coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]])'})  #343 (line in Coconut source)
    def _with_pair(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #343 (line in Coconut source)
        """
    Adds a field, where <<: *other adds the ones of another mapping that
    aren't here already, and that can be replaced later.
    """  #343 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #343 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #343 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #343 (line in Coconut source)
        if not _coconut_match_check_3:  #352 (line in Coconut source)
            if not TYPE_CHECKING:  #352 (line in Coconut source)
                _coconut_case_fact_4 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #352 (line in Coconut source)
                _coconut_case_fact_5 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_case_fact_4 == 3 else -1  #352 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5 == 2:  #352 (line in Coconut source)
                if _coconut_match_args_len == 2:  #352 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #352 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1]  #352 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list) or _coconut.isinstance(_coconut_match_temp_60, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_60, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_60) == 3) and ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_61, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_61) == 2) and (_coconut_match_temp_61[0] == "<<"):  #352 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_60[0]  #352 (line in Coconut source)
                        _coconut_match_set_name_repeated = _coconut_match_temp_60[2]  #352 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61[1]  #352 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_62, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #352 (line in Coconut source)
                            _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, Object, 'Object', 1)  # type: _coconut_matched_fields  #352 (line in Coconut source)
                            if _coconut_match_temp_63 is not None:  #352 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_63[0]  #352 (line in Coconut source)
                                if not _coconut_match_kwargs:  #352 (line in Coconut source)
                                    _coconut_match_check_3 = True  #352 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #352 (line in Coconut source)
                                _coconut_match_check_3 = None  #352 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_62, Object, 'Object', 1, ())  #352 (line in Coconut source)
                if _coconut_match_check_3:  #352 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #352 (line in Coconut source)
                    repeated = _coconut_match_set_name_repeated  #352 (line in Coconut source)
                    items = _coconut_match_set_name_items  #352 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_60, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #352 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((fields, _, repeated), ("<<", Object(items)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #352 (line in Coconut source)

                    return _coconut_tail_call_of(_merge)(fields, items, repeated)  #352 (line in Coconut source)

        if not _coconut_match_check_3:  #353 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5 == 2:  #353 (line in Coconut source)
                if _coconut_match_args_len == 2:  #353 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #353 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[1]  #353 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_64, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_64) == 3) and ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_65, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_65) == 2) and (_coconut_match_temp_65[0] == "<<"):  #353 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_64[0]  #353 (line in Coconut source)
                        _coconut_match_set_name_repeated = _coconut_match_temp_64[2]  #353 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_temp_65[1]  #353 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_66, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #353 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Array, 'Array', 1)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                            if _coconut_match_temp_67 is not None:  #353 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_67[0]  #353 (line in Coconut source)
                                if not _coconut_match_kwargs:  #353 (line in Coconut source)
                                    _coconut_match_check_3 = True  #353 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #353 (line in Coconut source)
                                _coconut_match_check_3 = None  #353 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_66, Array, 'Array', 1, ())  #353 (line in Coconut source)
                if _coconut_match_check_3:  #353 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #353 (line in Coconut source)
                    repeated = _coconut_match_set_name_repeated  #353 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #353 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #353 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((fields, _, repeated), ("<<", Array(elems)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #353 (line in Coconut source)

                    others = [elem.items for elem in elems if (isinstance)(elem, Object)]  #354 (line in Coconut source)
                    nothing_yet: T.Mapping[str, Value] = {}  #355 (line in Coconut source)
                    return _coconut_tail_call_of(_merge)(fields, reduce((lambda xs, ys: {**ys, **xs}), others, nothing_yet), repeated)  #356 (line in Coconut source)

        if not _coconut_match_check_3:  #357 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5 == 2:  #357 (line in Coconut source)
                if _coconut_match_args_len == 2:  #357 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #357 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1]  #357 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_68, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_68) == 3) and ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_69, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_69) == 2):  #357 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_68[0]  #357 (line in Coconut source)
                        _coconut_match_set_name_from_others = _coconut_match_temp_68[1]  #357 (line in Coconut source)
                        _coconut_match_set_name_repeated = _coconut_match_temp_68[2]  #357 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_69[0]  #357 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_69[1]  #357 (line in Coconut source)
                        if not _coconut_match_kwargs:  #357 (line in Coconut source)
                            _coconut_match_check_3 = True  #357 (line in Coconut source)
                if _coconut_match_check_3:  #357 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #357 (line in Coconut source)
                    from_others = _coconut_match_set_name_from_others  #357 (line in Coconut source)
                    repeated = _coconut_match_set_name_repeated  #357 (line in Coconut source)
                    key = _coconut_match_set_name_key  #357 (line in Coconut source)
                    value = _coconut_match_set_name_value  #357 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #357 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((fields, from_others, repeated), (key, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #357 (line in Coconut source)

                    twice = [key,] if key in fields and key not in from_others else []  #358 (line in Coconut source)
                    return (fields | {key: value}, from_others - {key}, repeated + twice)  #359 (line in Coconut source)



        if not _coconut_match_check_3:  #343 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_pair', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #343 (line in Coconut source)




def _merge(  #362 (line in Coconut source)
    fields: frozendict[str, Value],  #363 (line in Coconut source)
    others: T.Mapping[str, Value],  #364 (line in Coconut source)
    repeated: T.List[str]) -> (  #365 (line in Coconut source)
    _coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]]):  #366 (line in Coconut source)
    new = {key: value for key, value in others.items() if key not in fields}  #367 (line in Coconut source)
    return (fields | new, frozenset(new), repeated)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #362 (line in Coconut source)


_NULLS = frozenset(["null", "Null", "NULL", "~", ""])  #371 (line in Coconut source)
_TRUE = frozenset(  #372 (line in Coconut source)
    (cased  #373 (line in Coconut source)
    for word in ["y", "yes", "on", "true"]  #374 (line in Coconut source)
    for cased in (word, word.upper(), word.title())))  #375 (line in Coconut source)
_FALSE = frozenset(  #377 (line in Coconut source)
    (cased  #378 (line in Coconut source)
    for word in ["n", "no", "off", "false"]  #379 (line in Coconut source)
    for cased in (word, word.upper(), word.title())))  #380 (line in Coconut source)
_decimal = _re.compile(r"([+-]?[0-9]+)(\.[0-9]*)?([eE][+-]?[0-9]+)?")  #382 (line in Coconut source)
_whole = _re.compile(r"0x[0-9A-Fa-f]+|0o[0-7]+")  #383 (line in Coconut source)


if TYPE_CHECKING:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    def textToValue(style: Style, tag: Tag, text: str) -> Value:  #386 (line in Coconut source)
        """
    textToValue :: Style -> Tag -> Text -> Value
    -- what a scalar means: 1 is a Number, and yes is a Bool, unless it's in
    --  quotes or tagged as !!str
    """  #386 (line in Coconut source)

        if _coconut.bool():  #393 (line in Coconut source)
            _coconut_case_style_2 = _coconut_sentinel  #393 (line in Coconut source)
            return String(text)  #393 (line in Coconut source)
        if _coconut.bool():  #394 (line in Coconut source)
            return String(text)  #394 (line in Coconut source)
        if text in _NULLS:  #395 (line in Coconut source)
            return Null()  #395 (line in Coconut source)
        if text in _TRUE:  #396 (line in Coconut source)
            return Bool(True)  #396 (line in Coconut source)
        if text in _FALSE:  #397 (line in Coconut source)
            return Bool(False)  #397 (line in Coconut source)
        _coconut_case_match_to_1 = textToScientific(text)  #398 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #400 (line in Coconut source)
        if TYPE_CHECKING:  #400 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #400 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #400 (line in Coconut source)
            n = _coconut.unmatched  #400 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #400 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #400 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #400 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_70[0]  #400 (line in Coconut source)
                _coconut_case_match_check_1 = True  #400 (line in Coconut source)
        if _coconut_case_match_check_1:  #400 (line in Coconut source)
            n = _coconut_match_set_name_n  #400 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #400 (line in Coconut source)
            return Number(n)  #400 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #401 (line in Coconut source)
            if TYPE_CHECKING:  #401 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #401 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #401 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #401 (line in Coconut source)
                if _coconut_match_temp_71 is not None:  #401 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #401 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #401 (line in Coconut source)
                return String(text)  #401 (line in Coconut source)


        if _coconut_case_match_check_1 is False:  #399 (line in Coconut source)
            if TYPE_CHECKING:  #399 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #399 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #399 (line in Coconut source)
                    _coconut.match_already_handled()  #399 (line in Coconut source)
                else:  #399 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #399 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #399 (line in Coconut source)

        raise _coconut_MatchError('match textToScientific(text):', _coconut_case_match_to_1)  #399 (line in Coconut source)

else:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    @_coconut_match_params('2 style, tag, text', {"style": 'Style', "tag": 'Tag', "text": 'str', "return": 'Value'})  #386 (line in Coconut source)
    def textToValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #386 (line in Coconut source)
        """
    textToValue :: Style -> Tag -> Text -> Value
    -- what a scalar means: 1 is a Number, and yes is a Bool, unless it's in
    --  quotes or tagged as !!str
    """  #386 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #386 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #386 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #386 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #386 (line in Coconut source)
        if not _coconut_match_check_4:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("style" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (SingleQuoted, DoubleQuoted, Folded)):  #393 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_args[0]  #393 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #393 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_72  #393 (line in Coconut source)
                    if not _coconut_match_kwargs:  #393 (line in Coconut source)
                        _coconut_match_check_4 = True  #393 (line in Coconut source)
            if _coconut_match_check_4:  #393 (line in Coconut source)
                style = _coconut_match_set_name_style  #393 (line in Coconut source)
                text = _coconut_match_set_name_text  #393 (line in Coconut source)

                return _coconut_tail_call_of(String)(text)  #393 (line in Coconut source)

        if not _coconut_match_check_4:  #394 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #394 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #394 (line in Coconut source)
                if _coconut_match_args[1] == StrTag():  #394 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #394 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_73  #394 (line in Coconut source)
                    if not _coconut_match_kwargs:  #394 (line in Coconut source)
                        _coconut_match_check_4 = True  #394 (line in Coconut source)
            if _coconut_match_check_4:  #394 (line in Coconut source)
                text = _coconut_match_set_name_text  #394 (line in Coconut source)

                return _coconut_tail_call_of(String)(text)  #394 (line in Coconut source)

        if not _coconut_match_check_4:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #395 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #395 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_74  #395 (line in Coconut source)
                if not _coconut_match_kwargs:  #395 (line in Coconut source)
                    _coconut_match_check_4 = True  #395 (line in Coconut source)
            if _coconut_match_check_4:  #395 (line in Coconut source)
                text = _coconut_match_set_name_text  #395 (line in Coconut source)
                if text in _NULLS:  #395 (line in Coconut source)

                    return _coconut_tail_call_of(Null)()  #395 (line in Coconut source)
                else:  #395 (line in Coconut source)
                    _coconut_match_check_4 = False  #395 (line in Coconut source)

        if not _coconut_match_check_4:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #396 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #396 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_75  #396 (line in Coconut source)
                if not _coconut_match_kwargs:  #396 (line in Coconut source)
                    _coconut_match_check_4 = True  #396 (line in Coconut source)
            if _coconut_match_check_4:  #396 (line in Coconut source)
                text = _coconut_match_set_name_text  #396 (line in Coconut source)
                if text in _TRUE:  #396 (line in Coconut source)

                    return _coconut_tail_call_of(Bool)(True)  #396 (line in Coconut source)
                else:  #396 (line in Coconut source)
                    _coconut_match_check_4 = False  #396 (line in Coconut source)

        if not _coconut_match_check_4:  #397 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #397 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #397 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #397 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_76  #397 (line in Coconut source)
                if not _coconut_match_kwargs:  #397 (line in Coconut source)
                    _coconut_match_check_4 = True  #397 (line in Coconut source)
            if _coconut_match_check_4:  #397 (line in Coconut source)
                text = _coconut_match_set_name_text  #397 (line in Coconut source)
                if text in _FALSE:  #397 (line in Coconut source)

                    return _coconut_tail_call_of(Bool)(False)  #397 (line in Coconut source)
                else:  #397 (line in Coconut source)
                    _coconut_match_check_4 = False  #397 (line in Coconut source)

        if not _coconut_match_check_4:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #398 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #398 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #398 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_77  #398 (line in Coconut source)
                if not _coconut_match_kwargs:  #398 (line in Coconut source)
                    _coconut_match_check_4 = True  #398 (line in Coconut source)
            if _coconut_match_check_4:  #398 (line in Coconut source)
                text = _coconut_match_set_name_text  #398 (line in Coconut source)

                _coconut_case_match_to_1 = textToScientific(text)  #399 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #400 (line in Coconut source)
                if TYPE_CHECKING:  #400 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #400 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut.unmatched  #400 (line in Coconut source)
                    n = _coconut.unmatched  #400 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #400 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #400 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #400 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_70[0]  #400 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #400 (line in Coconut source)
                if _coconut_case_match_check_1:  #400 (line in Coconut source)
                    n = _coconut_match_set_name_n  #400 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #400 (line in Coconut source)
                    return _coconut_tail_call_of(Number)(n)  #400 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #401 (line in Coconut source)
                    if TYPE_CHECKING:  #401 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #401 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #401 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #401 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #401 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #401 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #401 (line in Coconut source)
                        return _coconut_tail_call_of(String)(text)  #401 (line in Coconut source)


                if _coconut_case_match_check_1 is False:  #399 (line in Coconut source)
                    if TYPE_CHECKING:  #399 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #399 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #399 (line in Coconut source)
                            _coconut.match_already_handled()  #399 (line in Coconut source)
                        else:  #399 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_1)  #399 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_1)  #399 (line in Coconut source)

                raise _coconut_MatchError('match textToScientific(text):', _coconut_case_match_to_1)  #399 (line in Coconut source)


        if _coconut_match_check_4 is False:  #386 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def textToValue', _coconut_match_args, _coconut_match_kwargs)  #386 (line in Coconut source)




@_coconut_tco  #404 (line in Coconut source)
def textToScientific(text: str) -> Maybe[T.Any]:  #404 (line in Coconut source)
    """
    textToScientific :: Text -> Either String Scientific
    -- the number that a scalar is, if it's one, as an int or a float if
    --  that has all of its digits
    """  #409 (line in Coconut source)
    if _whole.fullmatch(text):  #412 (line in Coconut source)
        return _coconut_tail_call_of(Just)(int(text, 0))  #411 (line in Coconut source)
    return _coconut_tail_call_of(_decimal_number)(_decimal.fullmatch(text))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textToScientific)  #404 (line in Coconut source)


if TYPE_CHECKING:  #417 (line in Coconut source)
    @_coconut_tco  #417 (line in Coconut source)
    def _decimal_number(m: T.Any) -> Maybe[T.Any]:  #417 (line in Coconut source)

        if m is None:  #419 (line in Coconut source)
            return nothing  #419 (line in Coconut source)
        _coconut_case_m_0 = m  #420 (line in Coconut source)
        if _coconut_case_m_0.group(2) is None and _coconut_case_m_0.group(3) is None:  #420 (line in Coconut source)
            return Just(int(_coconut_case_m_0.group(1)))  #420 (line in Coconut source)
        return Just(  #421 (line in Coconut source)
            _float_or_exact(m.group(1) + (m.group(2) or "").rstrip(".") + (m.group(3) or "")))  #422 (line in Coconut source)


else:  #417 (line in Coconut source)
    @_coconut_tco  #417 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'Maybe[T.Any]'})  #417 (line in Coconut source)
    def _decimal_number(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #417 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #417 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #417 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #417 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #417 (line in Coconut source)
        if not _coconut_match_check_5:  #419 (line in Coconut source)
            if _coconut_match_args_len == 1:  #419 (line in Coconut source)
                if _coconut_match_args[0] is None:  #419 (line in Coconut source)
                    if not _coconut_match_kwargs:  #419 (line in Coconut source)
                        _coconut_match_check_5 = True  #419 (line in Coconut source)
            if _coconut_match_check_5:  #419 (line in Coconut source)

                return nothing  #419 (line in Coconut source)

        if not _coconut_match_check_5:  #420 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #420 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #420 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #420 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_78  #420 (line in Coconut source)
                if not _coconut_match_kwargs:  #420 (line in Coconut source)
                    _coconut_match_check_5 = True  #420 (line in Coconut source)
            if _coconut_match_check_5:  #420 (line in Coconut source)
                m = _coconut_match_set_name_m  #420 (line in Coconut source)
                if m.group(2) is None and m.group(3) is None:  #420 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(int(m.group(1)))  #420 (line in Coconut source)
                else:  #420 (line in Coconut source)
                    _coconut_match_check_5 = False  #420 (line in Coconut source)

        if not _coconut_match_check_5:  #421 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #421 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #421 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_79  #421 (line in Coconut source)
                if not _coconut_match_kwargs:  #421 (line in Coconut source)
                    _coconut_match_check_5 = True  #421 (line in Coconut source)
            if _coconut_match_check_5:  #421 (line in Coconut source)
                m = _coconut_match_set_name_m  #421 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #421 (line in Coconut source)
                    _float_or_exact(m.group(1) + (m.group(2) or "").rstrip(".") + (m.group(3) or "")))  #422 (line in Coconut source)



        if _coconut_match_check_5 is False:  #417 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decimal_number', _coconut_match_args, _coconut_match_kwargs)  #417 (line in Coconut source)




def _values(events: _coconut.typing.Iterable[Event]) -> (_coconut.typing.Tuple[T.List[Warning], T.List[Value]]):  #426 (line in Coconut source)
    """The value of each document, and what's odd about them."""  #427 (line in Coconut source)
    start = _Decoding(None, None, frozendict(), ())  #428 (line in Coconut source)
    end = reduce(_decode_event, events, start)  #429 (line in Coconut source)
    if end.frames is not None:  #430 (line in Coconut source)
        raise UnexpectedEvent(nothing, nothing)  #431 (line in Coconut source)
    return list(end.warnings), _in_order(end.documents)  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #426 (line in Coconut source)


def _one_value(events: _coconut.typing.Iterable[Event]) -> (_coconut.typing.Tuple[T.List[Warning], Value]):  #435 (line in Coconut source)
    """A document that's empty is null."""  #436 (line in Coconut source)
    warnings, documents = _values(events)  #437 (line in Coconut source)
    _coconut_case_match_to_2 = documents  #438 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #439 (line in Coconut source)
    if not TYPE_CHECKING:  #439 (line in Coconut source)
        _coconut_case_fact_6 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #439 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_6 == 0:  #439 (line in Coconut source)
        if TYPE_CHECKING:  #439 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #439 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #439 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 0):  #439 (line in Coconut source)
            _coconut_case_match_check_2 = True  #439 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #439 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #439 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #439 (line in Coconut source)
        return warnings, Null()  #440 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #441 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_6 == 1:  #441 (line in Coconut source)
            if TYPE_CHECKING:  #441 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #441 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #441 (line in Coconut source)
                _coconut_match_set_name_document = _coconut.unmatched  #441 (line in Coconut source)
                document = _coconut.unmatched  #441 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 1):  #441 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_case_match_to_2[0]  #441 (line in Coconut source)
                _coconut_case_match_check_2 = True  #441 (line in Coconut source)
            if _coconut_case_match_check_2:  #441 (line in Coconut source)
                document = _coconut_match_set_name_document  #441 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #441 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [document]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #441 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #441 (line in Coconut source)
            return warnings, document  #442 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #443 (line in Coconut source)
        raise MultipleDocuments()  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_value)  #435 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #447 (line in Coconut source)
if TYPE_CHECKING:  #447 (line in Coconut source)
    _Result = _coconut.TypeAliasType("_Result", 'Either[ParseException, (_coconut.typing.Tuple[T.List[Warning], _coconut_typevar_A_2])]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #447 (line in Coconut source)
else:  #447 (line in Coconut source)
    _Result = _coconut_type_alias('_Result', 'Either[ParseException, (_coconut.typing.Tuple[T.List[Warning], _coconut_typevar_A_2])]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #447 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #450 (line in Coconut source)

@_coconut_tco  #451 (line in Coconut source)
def _attempt(decode: _coconut.typing.Callable[[], (_coconut.typing.Tuple[T.List[Warning], _coconut_typevar_A_3])]) -> _Result[_coconut_typevar_A_3]:  #450 (line in Coconut source)
    try:  #451 (line in Coconut source)
        return Right(decode())  #452 (line in Coconut source)
    except ParseException as err:  #453 (line in Coconut source)
        return _coconut_tail_call_of(Left)(err)  #454 (line in Coconut source)
    except YamlException as problem:  #455 (line in Coconut source)
        return _coconut_tail_call_of(Left)(InvalidYaml(Just(problem)))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #450 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def _parsed(tp: T.Any, value: Value) -> Either:  #459 (line in Coconut source)
    return _coconut_tail_call_of(_with_path_prefix)(parseJSON(tp, value))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #459 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def _parsed_all(tp: T.Any, values: T.List[Value]) -> Either[str, T.List[T.Any]]:  #462 (line in Coconut source)
    results = [_parsed(tp, value) for value in values]  #463 (line in Coconut source)
    failures = [result for result in results if (isinstance)(result, Left)]  #464 (line in Coconut source)
    if failures:  #465 (line in Coconut source)
        return failures[0]  #465 (line in Coconut source)
    return _coconut_tail_call_of(Right)([result.x for result in results])  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed_all)  #462 (line in Coconut source)


def _decode_one(tp: T.Any, events: _coconut.typing.Iterable[Event]) -> _Result[Either]:  #468 (line in Coconut source)
    if TYPE_CHECKING:  #469 (line in Coconut source)
        _coconut_lambda_0 = (lambda found: ((found[0], _parsed(tp, found[1]))))  #470 (line in Coconut source)
    else:  #470 (line in Coconut source)
        def _coconut_lambda_0(found):  #470 (line in Coconut source)
            return (found[0], _parsed(tp, found[1]))  #470 (line in Coconut source)

    return (fmap)(  #469 (line in Coconut source)
        ((lambda found: ((found[0], _parsed(tp, found[1])))) if TYPE_CHECKING else _coconut_lambda_0),  #470 (line in Coconut source)
        _attempt(lambda: _one_value(events)))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_one)  #468 (line in Coconut source)


def _decode_all(tp: T.Any, events: _coconut.typing.Iterable[Event]) -> _Result[Either]:  #474 (line in Coconut source)
    if TYPE_CHECKING:  #475 (line in Coconut source)
        _coconut_lambda_1 = (lambda found: ((found[0], _parsed_all(tp, found[1]))))  #476 (line in Coconut source)
    else:  #476 (line in Coconut source)
        def _coconut_lambda_1(found):  #476 (line in Coconut source)
            return (found[0], _parsed_all(tp, found[1]))  #476 (line in Coconut source)

    return (fmap)(  #475 (line in Coconut source)
        ((lambda found: ((found[0], _parsed_all(tp, found[1])))) if TYPE_CHECKING else _coconut_lambda_1),  #476 (line in Coconut source)
        _attempt(lambda: _values(events)))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_all)  #474 (line in Coconut source)


if TYPE_CHECKING:  #480 (line in Coconut source)
    @_coconut_tco  #480 (line in Coconut source)
    def _flattened(result: _Result[Either]) -> _Result[T.Any]:  #480 (line in Coconut source)
        """A value of the wrong type as an error like any other."""  #480 (line in Coconut source)

        _coconut_case_fields_18 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #484 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #483 (line in Coconut source)
            _coconut_case_item_22 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #483 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_22, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_22, (_coconut.str, _coconut.bytes))  #483 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_22) == 2  #483 (line in Coconut source)
            _coconut_case_item_23 = _coconut_case_item_22[1]  # pyright: ignore[reportGeneralTypeIssues]  #483 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, Left)  #483 (line in Coconut source)
            message = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_23))[0]  #483 (line in Coconut source)
            return Left(AesonException(message))  #483 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #484 (line in Coconut source)
            _coconut_case_item_24 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #484 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_24, (_coconut.str, _coconut.bytes))  #484 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_24) == 2  #484 (line in Coconut source)
            _coconut_case_item_25 = _coconut_case_item_24[1]  # pyright: ignore[reportGeneralTypeIssues]  #484 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_25, Right)  #484 (line in Coconut source)
            warnings = _coconut_case_item_24[0]  # pyright: ignore[reportGeneralTypeIssues]  #484 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_25))[0]  #484 (line in Coconut source)
            return Right((warnings, x))  #484 (line in Coconut source)
        failed = result  #485 (line in Coconut source)
        return failed  #485 (line in Coconut source)


else:  #480 (line in Coconut source)
    @_coconut_tco  #480 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '_Result[Either]', "return": '_Result[T.Any]'})  #480 (line in Coconut source)
    def _flattened(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #480 (line in Coconut source)
        """A value of the wrong type as an error like any other."""  #480 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #480 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #480 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #480 (line in Coconut source)
        if not TYPE_CHECKING:  #480 (line in Coconut source)
            _coconut_match_temp_80 = _coconut_sentinel  #480 (line in Coconut source)
        if not _coconut_match_check_6:  #483 (line in Coconut source)
            if not TYPE_CHECKING:  #483 (line in Coconut source)
                _coconut_case_fact_7 = (_coconut.isinstance(_coconut_match_args[0], Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) if _coconut_match_args_len == 1 else False  #483 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_7:  #483 (line in Coconut source)
                if _coconut_match_args_len == 1:  #483 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[0]  #483 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_81, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #483 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_fields(_coconut_match_temp_81, Right, 'Right', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
                        if _coconut_match_temp_80 is not None:  #483 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut_match_temp_80[0]  #483 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list) or _coconut.isinstance(_coconut_match_temp_82, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_82, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_82) == 2):  #483 (line in Coconut source)
                                _coconut_match_temp_83 = _coconut_match_temp_82[1]  #483 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_83, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #483 (line in Coconut source)
                                    _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Left, 'Left', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
                                    if _coconut_match_temp_84 is not None:  #483 (line in Coconut source)
                                        _coconut_match_set_name_message = _coconut_match_temp_84[0]  #483 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #483 (line in Coconut source)
                                            _coconut_match_check_6 = True  #483 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_84 is None:  #483 (line in Coconut source)
                                        _coconut_match_check_6 = None  #483 (line in Coconut source)
                                        _coconut_match_left_out_3 = (_coconut_match_temp_83, Left, 'Left', 1, ())  #483 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_80 is None:  #483 (line in Coconut source)
                            _coconut_match_check_6 = None  #483 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_81, Right, 'Right', 1, ())  #483 (line in Coconut source)
                if _coconut_match_check_6:  #483 (line in Coconut source)
                    message = _coconut_match_set_name_message  #483 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_82, _coconut.str_like_types)):  #483 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((_, Left(message))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #483 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(AesonException(message))  #483 (line in Coconut source)

        if not _coconut_match_check_6:  #484 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_7:  #484 (line in Coconut source)
                if _coconut_match_args_len == 1:  #484 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[0]  #484 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_85, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #484 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_85, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_80 is not _coconut_match_temp_85 else _coconut_match_temp_85  # type: _coconut_matched_fields  #484 (line in Coconut source)
                        if _coconut_match_temp_86 is not None:  #484 (line in Coconut source)
                            _coconut_match_temp_87 = _coconut_match_temp_86[0]  #484 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_87, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_87, _coconut.list) or _coconut.isinstance(_coconut_match_temp_87, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_87, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_87) == 2):  #484 (line in Coconut source)
                                _coconut_match_set_name_warnings = _coconut_match_temp_87[0]  #484 (line in Coconut source)
                                _coconut_match_temp_88 = _coconut_match_temp_87[1]  #484 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_88, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #484 (line in Coconut source)
                                    _coconut_match_temp_89 = _coconut_match_fields(_coconut_match_temp_88, Right, 'Right', 1)  # type: _coconut_matched_fields  #484 (line in Coconut source)
                                    if _coconut_match_temp_89 is not None:  #484 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_89[0]  #484 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #484 (line in Coconut source)
                                            _coconut_match_check_6 = True  #484 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_89 is None:  #484 (line in Coconut source)
                                        _coconut_match_check_6 = None  #484 (line in Coconut source)
                                        _coconut_match_left_out_3 = (_coconut_match_temp_88, Right, 'Right', 1, ())  #484 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_86 is None:  #484 (line in Coconut source)
                            _coconut_match_check_6 = None  #484 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_85, Right, 'Right', 1, ())  #484 (line in Coconut source)
                if _coconut_match_check_6:  #484 (line in Coconut source)
                    warnings = _coconut_match_set_name_warnings  #484 (line in Coconut source)
                    x = _coconut_match_set_name_x  #484 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_87, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_87, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_87, _coconut.str_like_types)):  #484 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((warnings, Right(x))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #484 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((warnings, x))  #484 (line in Coconut source)

        if not _coconut_match_check_6:  #485 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("failed" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("failed")  #485 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_match_temp_90  #485 (line in Coconut source)
                if not _coconut_match_kwargs:  #485 (line in Coconut source)
                    _coconut_match_check_6 = True  #485 (line in Coconut source)
            if _coconut_match_check_6:  #485 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #485 (line in Coconut source)

                return failed  #485 (line in Coconut source)



        if not _coconut_match_check_6:  #480 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flattened', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_3)  #480 (line in Coconut source)




@_coconut_tco  #488 (line in Coconut source)
def _from_source(  #488 (line in Coconut source)
    decode: _coconut.typing.Callable[[_coconut.typing.Iterable[Event]], _Result[T.Any]],  #489 (line in Coconut source)
    source: ConduitT  #490 (line in Coconut source)
    ) -> IO[_Result[T.Any]]:  #491 (line in Coconut source)
    """Decodes what a conduit gives."""  #492 (line in Coconut source)
    run = runConduitRes((_coconut_op_U2e_U7c)(source, sinkList))  #493 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _collected(decode, run))  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_source)  #488 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def _collected(  #497 (line in Coconut source)
    decode: _coconut.typing.Callable[[_coconut.typing.Iterable[Event]], _Result[T.Any]],  #498 (line in Coconut source)
    run: IO[T.List[Event]]  #499 (line in Coconut source)
    ) -> _Result[T.Any]:  #500 (line in Coconut source)
    _coconut_case_match_to_3 = _attempt(lambda: ([], unIO(run)))  #501 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #502 (line in Coconut source)
    if TYPE_CHECKING:  #502 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #502 (line in Coconut source)
        _coconut_match_set_name_events = _coconut.unmatched  #502 (line in Coconut source)
        events = _coconut.unmatched  #502 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #502 (line in Coconut source)
        _coconut_match_temp_91 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #502 (line in Coconut source)
        if _coconut_match_temp_91 is not None:  #502 (line in Coconut source)
            _coconut_match_temp_92 = _coconut_match_temp_91[0]  #502 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list) or _coconut.isinstance(_coconut_match_temp_92, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_92, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_92) == 2):  #502 (line in Coconut source)
                _coconut_match_set_name_events = _coconut_match_temp_92[1]  #502 (line in Coconut source)
                _coconut_case_match_check_3 = True  #502 (line in Coconut source)
    if _coconut_case_match_check_3:  #502 (line in Coconut source)
        events = _coconut_match_set_name_events  #502 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_92, _coconut.str_like_types)):  #502 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, events))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #502 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #502 (line in Coconut source)
        return _coconut_tail_call_of(decode)(events)  #503 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #504 (line in Coconut source)
        if TYPE_CHECKING:  #504 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #504 (line in Coconut source)
        failed = _coconut_case_match_to_3  #504 (line in Coconut source)
        return failed  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #497 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def decodeHelper(tp: T.Any, source: ConduitT) -> IO[_Result[Either]]:  #508 (line in Coconut source)
    """
    decodeHelper :: FromJSON a => ConduitM () Event Parse () -> IO (Either ParseException ([Warning], Either String a))
    -- decodes the events that a conduit gives, for the functions of Text.Libyaml
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(_from_source)(_coconut_partial(_decode_one, tp), source)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHelper)  #508 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def decodeAllHelper(tp: T.Any, source: ConduitT) -> IO[_Result[Either]]:  #516 (line in Coconut source)
    """
    decodeAllHelper :: FromJSON a => ConduitM () Event Parse () -> IO (Either ParseException ([Warning], Either String [a]))
    """  #519 (line in Coconut source)
    return _coconut_tail_call_of(_from_source)(_coconut_partial(_decode_all, tp), source)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAllHelper)  #516 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def decodeHelper_(tp: T.Any, source: ConduitT) -> IO[_Result[T.Any]]:  #523 (line in Coconut source)
    """
    decodeHelper_ :: FromJSON a => ConduitM () Event Parse () -> IO (Either ParseException ([Warning], a))
    -- where every exception, except asynchronous ones, is a ParseException
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(_catching)(_from_source(_coconut_base_compose(_coconut_partial(_decode_one, tp), (_flattened, 0, False)), source))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHelper_)  #523 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def decodeAllHelper_(tp: T.Any, source: ConduitT) -> IO[_Result[T.Any]]:  #531 (line in Coconut source)
    """
    decodeAllHelper_ :: FromJSON a => ConduitM () Event Parse () -> IO (Either ParseException ([Warning], [a]))
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of(_catching)(_from_source(_coconut_base_compose(_coconut_partial(_decode_all, tp), (_flattened, 0, False)), source))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAllHelper_)  #531 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def _catching(  #538 (line in Coconut source)
    decoded: IO[_Result[T.Any]]  #539 (line in Coconut source)
    ) -> IO[_Result[T.Any]]:  #540 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _caught(decoded))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catching)  #538 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def _caught(decoded: IO[_Result[T.Any]]) -> _Result[T.Any]:  #543 (line in Coconut source)
    try:  #544 (line in Coconut source)
        return unIO(decoded)  #545 (line in Coconut source)
    except SomeAsyncException:  #546 (line in Coconut source)
        raise  #547 (line in Coconut source)
    except Exception as err:  #548 (line in Coconut source)
        return _coconut_tail_call_of(Left)(OtherParseException(err))  #549 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caught)  #543 (line in Coconut source)


if TYPE_CHECKING:  #555 (line in Coconut source)
    StringStyle = _coconut.TypeAliasType("StringStyle", '_coconut.typing.Callable[[str], (_coconut.typing.Tuple[Tag, Style])]')  # type: _coconut.typing.TypeAlias  #555 (line in Coconut source)
else:  #555 (line in Coconut source)
    StringStyle = _coconut_type_alias('StringStyle', '_coconut.typing.Callable[[str], (_coconut.typing.Tuple[Tag, Style])]', _coconut.globals())  #555 (line in Coconut source)



#: specialStrings :: HashSet Text
#: -- strings that would be something else without quotes
specialStrings: frozenset[str] = frozenset(  #560 (line in Coconut source)
    "y Y yes Yes YES n N no No NO true True TRUE false False FALSE on On ON off Off OFF null Null NULL ~ *".split())  #561 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #560 (line in Coconut source)
    _coconut.globals())  #561 (line in Coconut source)


def isNumeric(text: str) -> bool:  #565 (line in Coconut source)
    return (isinstance)(textToScientific(text), Just)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNumeric)  #565 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def isSpecialString(text: str) -> bool:  #568 (line in Coconut source)
    """
    isSpecialString :: Text -> Bool
    -- whether a string needs quotes, since it would be a Bool, a Number, or Null without them
    """  #572 (line in Coconut source)
    if text in specialStrings:  #573 (line in Coconut source)
        return True  #573 (line in Coconut source)
    return _coconut_tail_call_of(isNumeric)(text)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSpecialString)  #568 (line in Coconut source)


if TYPE_CHECKING:  #576 (line in Coconut source)
    def defaultStringStyle(text: str) -> (_coconut.typing.Tuple[Tag, Style]):  #576 (line in Coconut source)
        """
    defaultStringStyle :: StringStyle
    -- a block for strings with line breaks, quotes for special ones, and nothing otherwise
    """  #576 (line in Coconut source)

        if "\n" in text:  #582 (line in Coconut source)
            return (NoTag(), Literal())  #582 (line in Coconut source)
        if isSpecialString(text):  #583 (line in Coconut source)
            return (NoTag(), SingleQuoted())  #583 (line in Coconut source)
        return (NoTag(), PlainNoTag())  #584 (line in Coconut source)


else:  #576 (line in Coconut source)
    @_coconut_match_params('0 text', {"text": 'str', "return": '(_coconut.typing.Tuple[Tag, Style])'})  #576 (line in Coconut source)
    def defaultStringStyle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #576 (line in Coconut source)
        """
    defaultStringStyle :: StringStyle
    -- a block for strings with line breaks, quotes for special ones, and nothing otherwise
    """  #576 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #576 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #576 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #576 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #576 (line in Coconut source)
        if not _coconut_match_check_7:  #582 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #582 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #582 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #582 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_93  #582 (line in Coconut source)
                if not _coconut_match_kwargs:  #582 (line in Coconut source)
                    _coconut_match_check_7 = True  #582 (line in Coconut source)
            if _coconut_match_check_7:  #582 (line in Coconut source)
                text = _coconut_match_set_name_text  #582 (line in Coconut source)
                if "\n" in text:  #582 (line in Coconut source)

                    return (NoTag(), Literal())  #582 (line in Coconut source)
                else:  #582 (line in Coconut source)
                    _coconut_match_check_7 = False  #582 (line in Coconut source)

        if not _coconut_match_check_7:  #583 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #583 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #583 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #583 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_94  #583 (line in Coconut source)
                if not _coconut_match_kwargs:  #583 (line in Coconut source)
                    _coconut_match_check_7 = True  #583 (line in Coconut source)
            if _coconut_match_check_7:  #583 (line in Coconut source)
                text = _coconut_match_set_name_text  #583 (line in Coconut source)
                if isSpecialString(text):  #583 (line in Coconut source)

                    return (NoTag(), SingleQuoted())  #583 (line in Coconut source)
                else:  #583 (line in Coconut source)
                    _coconut_match_check_7 = False  #583 (line in Coconut source)

        if not _coconut_match_check_7:  #584 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #584 (line in Coconut source)
            if _coconut_match_args_len == 1:  #584 (line in Coconut source)
                if not _coconut_match_kwargs:  #584 (line in Coconut source)
                    _coconut_match_check_7 = True  #584 (line in Coconut source)
            if _coconut_match_check_7:  #584 (line in Coconut source)

                return (NoTag(), PlainNoTag())  #584 (line in Coconut source)



        if _coconut_match_check_7 is False:  #576 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def defaultStringStyle', _coconut_match_args, _coconut_match_kwargs)  #576 (line in Coconut source)




if TYPE_CHECKING:  #587 (line in Coconut source)
    @_coconut_tco  #587 (line in Coconut source)
    def stringScalar(style: StringStyle, anchor: Anchor, text: str) -> Event:  #587 (line in Coconut source)
        """
    stringScalar :: StringStyle -> Maybe Text -> Text -> Event
    """  #587 (line in Coconut source)

        if text == "":  #592 (line in Coconut source)
            return EventScalar("", NoTag(), SingleQuoted(), anchor)  #592 (line in Coconut source)
        tag, how = style(text)  #594 (line in Coconut source)
        return EventScalar(text, tag, how, anchor)  #595 (line in Coconut source)


else:  #587 (line in Coconut source)
    @_coconut_tco  #587 (line in Coconut source)
    @_coconut_match_params('0 style, anchor, text', {"style": 'StringStyle', "anchor": 'Anchor', "text": 'str', "return": 'Event'})  #587 (line in Coconut source)
    def stringScalar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #587 (line in Coconut source)
        """
    stringScalar :: StringStyle -> Maybe Text -> Text -> Event
    """  #587 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #587 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #587 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #587 (line in Coconut source)
        if not _coconut_match_check_8:  #592 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("anchor" not in _coconut_match_kwargs):  #592 (line in Coconut source)
                if _coconut_match_args[2] == "":  #592 (line in Coconut source)
                    _coconut_match_set_name_anchor = _coconut_match_args[1]  #592 (line in Coconut source)
                    if not _coconut_match_kwargs:  #592 (line in Coconut source)
                        _coconut_match_check_8 = True  #592 (line in Coconut source)
            if _coconut_match_check_8:  #592 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #592 (line in Coconut source)

                return _coconut_tail_call_of(EventScalar)("", NoTag(), SingleQuoted(), anchor)  #592 (line in Coconut source)

        if not _coconut_match_check_8:  #593 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("anchor" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #593 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #593 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("anchor")  #593 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #593 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_95  #593 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_96  #593 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_97  #593 (line in Coconut source)
                if not _coconut_match_kwargs:  #593 (line in Coconut source)
                    _coconut_match_check_8 = True  #593 (line in Coconut source)
            if _coconut_match_check_8:  #593 (line in Coconut source)
                style = _coconut_match_set_name_style  #593 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #593 (line in Coconut source)
                text = _coconut_match_set_name_text  #593 (line in Coconut source)

                tag, how = style(text)  #594 (line in Coconut source)
                return _coconut_tail_call_of(EventScalar)(text, tag, how, anchor)  #595 (line in Coconut source)



        if _coconut_match_check_8 is False:  #587 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def stringScalar', _coconut_match_args, _coconut_match_kwargs)  #587 (line in Coconut source)




def objToStream(style: StringStyle, x: T.Any) -> T.List[Event]:  #598 (line in Coconut source)
    """
    objToStream :: ToJSON a => StringStyle -> a -> [Event]
    -- a document with a value in it
    """  #602 (line in Coconut source)
    return [  #603 (line in Coconut source)
        EventStreamStart(),  #604 (line in Coconut source)
        EventDocumentStart(),  #605 (line in Coconut source)
        *objToEvents(style, x),  #606 (line in Coconut source)
        EventDocumentEnd(),  #607 (line in Coconut source)
        EventStreamEnd()]  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(objToStream)  #598 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def objToEvents(style: StringStyle, x: T.Any) -> _coconut.typing.Iterable[Event]:  #612 (line in Coconut source)
    """
    objToEvents :: ToJSON a => StringStyle -> a -> [Event] -> [Event]
    -- just the value's events (in Haskell, before the ones that it's given)
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(_next_event, style), (toJSON(x), None))  #617 (line in Coconut source)


# What's left to write is a linked list, of values and of the events that end collections.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(objToEvents)  #612 (line in Coconut source)


if TYPE_CHECKING:  #621 (line in Coconut source)
    _Todo = _coconut.TypeAliasType("_Todo", '_coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Union[Value, Event], T.Any])]')  # type: _coconut.typing.TypeAlias  #621 (line in Coconut source)
else:  #621 (line in Coconut source)
    _Todo = _coconut_type_alias('_Todo', '_coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Union[Value, Event], T.Any])]', _coconut.globals())  #621 (line in Coconut source)



if TYPE_CHECKING:  #624 (line in Coconut source)
    def _next_event(style: StringStyle, todo: _Todo) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Event, _Todo])]:  #624 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #624 (line in Coconut source)
            if todo is None or _coconut.isinstance(todo, _coconut.tuple) and _coconut.len(todo) == 2:  #624 (line in Coconut source)
                pass  #624 (line in Coconut source)
            else:  #624 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(todo, todo if not _coconut.isinstance(todo, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #624 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #627 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #628 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #632 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #638 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #641 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #644 (line in Coconut source)
        if todo is None:  #626 (line in Coconut source)
            return None  #626 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #627 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #627 (line in Coconut source)
            _coconut_case_item_26 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #627 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_26, String)  #627 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(String)(_coconut_case_item_26))[0]  #627 (line in Coconut source)
            _coconut_case_rest_7 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #627 (line in Coconut source)
            return (stringScalar(style, nothing, text), _coconut_case_rest_7)  #627 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #628 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #628 (line in Coconut source)
            elems = _coconut_sentinel  #628 (line in Coconut source)
            _coconut_case_item_27 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #628 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, Array)  #628 (line in Coconut source)
            _coconut_case_rest_8 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #628 (line in Coconut source)
            return (EventSequenceStart(NoTag(), AnySequence(), nothing),  #629 (line in Coconut source)
                _before(elems, (EventSequenceEnd(), _coconut_case_rest_8)))  #630 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #632 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #632 (line in Coconut source)
            items = _coconut_sentinel  #632 (line in Coconut source)
            _coconut_case_item_28 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #632 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, Object)  #632 (line in Coconut source)
            _coconut_case_rest_9 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #632 (line in Coconut source)
            fields = [part for key, value in items.items() for part in (String(key), value)]  #633 (line in Coconut source)
            return (  #634 (line in Coconut source)
                EventMappingStart(NoTag(), AnyMapping(), nothing),  #635 (line in Coconut source)
                _before(fields, (EventMappingEnd(), _coconut_case_rest_9)))  #636 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #638 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #638 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #638 (line in Coconut source)
            _coconut_case_item_29 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #638 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_29, _coconut_case_instance_6)  #638 (line in Coconut source)
            _coconut_case_rest_10 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #638 (line in Coconut source)
            return (EventScalar("null", NullTag(), PlainNoTag(), nothing), _coconut_case_rest_10)  #639 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #641 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #641 (line in Coconut source)
            b = _coconut_sentinel  #641 (line in Coconut source)
            _coconut_case_item_30 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #641 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, Bool)  #641 (line in Coconut source)
            _coconut_case_rest_11 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #641 (line in Coconut source)
            return (EventScalar("true" if b else "false", BoolTag(), PlainNoTag(), nothing), _coconut_case_rest_11)  #642 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #644 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #644 (line in Coconut source)
            n = _coconut_sentinel  #644 (line in Coconut source)
            _coconut_case_item_31 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #644 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_31, Number)  #644 (line in Coconut source)
            _coconut_case_rest_12 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #644 (line in Coconut source)
            return (EventScalar(_written(None, "", n), IntTag(), PlainNoTag(), nothing), _coconut_case_rest_12)  #645 (line in Coconut source)
        # an event that ends a collection
        _coconut.must_not_be_text(_coconut.matched_text((todo,)))  #648 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2:  #648 (line in Coconut source)
            event = _coconut_sentinel  #648 (line in Coconut source)
            _coconut_case_rest_13 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #648 (line in Coconut source)
            return (T.cast(Event, event), _coconut_case_rest_13)  #648 (line in Coconut source)


        raise _coconut.NotImplementedError  #624 (line in Coconut source)
else:  #624 (line in Coconut source)
    @_coconut_match_params('2 style, todo', {"style": 'StringStyle', "todo": '_Todo', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[Event, _Todo])]'})  #624 (line in Coconut source)
    def _next_event(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #624 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #624 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #624 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #624 (line in Coconut source)
        if not _coconut_match_check_9:  #626 (line in Coconut source)
            if _coconut_match_args_len == 2:  #626 (line in Coconut source)
                if _coconut_match_args[1] is None:  #626 (line in Coconut source)
                    if not _coconut_match_kwargs:  #626 (line in Coconut source)
                        _coconut_match_check_9 = True  #626 (line in Coconut source)
            if _coconut_match_check_9:  #626 (line in Coconut source)

                return None  #626 (line in Coconut source)

        if not _coconut_match_check_9:  #627 (line in Coconut source)
            if not TYPE_CHECKING:  #627 (line in Coconut source)
                _coconut_case_fact_8 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #627 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_8 == 2:  #627 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #627 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_args[0]  #627 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_args[1]  #627 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_98, _coconut.list) or _coconut.isinstance(_coconut_match_temp_98, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_98, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_98) == 2):  #627 (line in Coconut source)
                        _coconut_match_temp_99 = _coconut_match_temp_98[0]  #627 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_98[1]  #627 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_99, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #627 (line in Coconut source)
                            _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_99, String, 'String', 1)  # type: _coconut_matched_fields  #627 (line in Coconut source)
                            if _coconut_match_temp_100 is not None:  #627 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_100[0]  #627 (line in Coconut source)
                                if not _coconut_match_kwargs:  #627 (line in Coconut source)
                                    _coconut_match_check_9 = True  #627 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_100 is None:  #627 (line in Coconut source)
                                _coconut_match_check_9 = None  #627 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_99, String, 'String', 1, ())  #627 (line in Coconut source)
                if _coconut_match_check_9:  #627 (line in Coconut source)
                    style = _coconut_match_set_name_style  #627 (line in Coconut source)
                    text = _coconut_match_set_name_text  #627 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #627 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_98, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_98, _coconut.str_like_types)):  #627 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(style, (String(text), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #627 (line in Coconut source)

                    return (stringScalar(style, nothing, text), rest)  #627 (line in Coconut source)

        if not _coconut_match_check_9:  #628 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_8 == 2:  #628 (line in Coconut source)
                if _coconut_match_args_len == 2:  #628 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[1]  #628 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_101, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_101, _coconut.list) or _coconut.isinstance(_coconut_match_temp_101, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_101, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_101) == 2):  #628 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut_match_temp_101[0]  #628 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_101[1]  #628 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_102, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #628 (line in Coconut source)
                            _coconut_match_temp_103 = _coconut_match_fields(_coconut_match_temp_102, Array, 'Array', 1)  # type: _coconut_matched_fields  #628 (line in Coconut source)
                            if _coconut_match_temp_103 is not None:  #628 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_103[0]  #628 (line in Coconut source)
                                if not _coconut_match_kwargs:  #628 (line in Coconut source)
                                    _coconut_match_check_9 = True  #628 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_103 is None:  #628 (line in Coconut source)
                                _coconut_match_check_9 = None  #628 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_102, Array, 'Array', 1, ())  #628 (line in Coconut source)
                if _coconut_match_check_9:  #628 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #628 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #628 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_101, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_101, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_101, _coconut.str_like_types)):  #628 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (Array(elems), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #628 (line in Coconut source)

                    return (EventSequenceStart(NoTag(), AnySequence(), nothing),  #629 (line in Coconut source)
                        _before(elems, (EventSequenceEnd(), rest)))  #630 (line in Coconut source)

        if not _coconut_match_check_9:  #632 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_8 == 2:  #632 (line in Coconut source)
                if _coconut_match_args_len == 2:  #632 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_args[1]  #632 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_104, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_104, _coconut.list) or _coconut.isinstance(_coconut_match_temp_104, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_104, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_104) == 2):  #632 (line in Coconut source)
                        _coconut_match_temp_105 = _coconut_match_temp_104[0]  #632 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_104[1]  #632 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_105, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #632 (line in Coconut source)
                            _coconut_match_temp_106 = _coconut_match_fields(_coconut_match_temp_105, Object, 'Object', 1)  # type: _coconut_matched_fields  #632 (line in Coconut source)
                            if _coconut_match_temp_106 is not None:  #632 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_106[0]  #632 (line in Coconut source)
                                if not _coconut_match_kwargs:  #632 (line in Coconut source)
                                    _coconut_match_check_9 = True  #632 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_106 is None:  #632 (line in Coconut source)
                                _coconut_match_check_9 = None  #632 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_105, Object, 'Object', 1, ())  #632 (line in Coconut source)
                if _coconut_match_check_9:  #632 (line in Coconut source)
                    items = _coconut_match_set_name_items  #632 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #632 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_104, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_104, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_104, _coconut.str_like_types)):  #632 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (Object(items), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #632 (line in Coconut source)

                    fields = [part for key, value in items.items() for part in (String(key), value)]  #633 (line in Coconut source)
                    return (EventMappingStart(NoTag(), AnyMapping(), nothing),  #635 (line in Coconut source)
                        _before(fields, (EventMappingEnd(), rest)))  #636 (line in Coconut source)

        if not _coconut_match_check_9:  #638 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_8 == 2:  #638 (line in Coconut source)
                if _coconut_match_args_len == 2:  #638 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1]  #638 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list) or _coconut.isinstance(_coconut_match_temp_107, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_107, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_107) == 2):  #638 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_match_temp_107[0]  #638 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_107[1]  #638 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_108, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #638 (line in Coconut source)
                            _coconut_match_temp_109 = _coconut_match_fields(_coconut_match_temp_108, Null, 'Null', 0)  # type: _coconut_matched_fields  #638 (line in Coconut source)
                            if _coconut_match_temp_109 is not None:  #638 (line in Coconut source)
                                if not _coconut_match_kwargs:  #638 (line in Coconut source)
                                    _coconut_match_check_9 = True  #638 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_109 is None:  #638 (line in Coconut source)
                                _coconut_match_check_9 = None  #638 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_108, Null, 'Null', 0, ())  #638 (line in Coconut source)
                if _coconut_match_check_9:  #638 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #638 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_107, _coconut.str_like_types)):  #638 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (Null(), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #638 (line in Coconut source)

                    return (EventScalar("null", NullTag(), PlainNoTag(), nothing), rest)  #639 (line in Coconut source)

        if not _coconut_match_check_9:  #641 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_8 == 2:  #641 (line in Coconut source)
                if _coconut_match_args_len == 2:  #641 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_args[1]  #641 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list) or _coconut.isinstance(_coconut_match_temp_110, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_110, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_110) == 2):  #641 (line in Coconut source)
                        _coconut_match_temp_111 = _coconut_match_temp_110[0]  #641 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_110[1]  #641 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_111, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #641 (line in Coconut source)
                            _coconut_match_temp_112 = _coconut_match_fields(_coconut_match_temp_111, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #641 (line in Coconut source)
                            if _coconut_match_temp_112 is not None:  #641 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_112[0]  #641 (line in Coconut source)
                                if not _coconut_match_kwargs:  #641 (line in Coconut source)
                                    _coconut_match_check_9 = True  #641 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_112 is None:  #641 (line in Coconut source)
                                _coconut_match_check_9 = None  #641 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_111, Bool, 'Bool', 1, ())  #641 (line in Coconut source)
                if _coconut_match_check_9:  #641 (line in Coconut source)
                    b = _coconut_match_set_name_b  #641 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #641 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_110, _coconut.str_like_types)):  #641 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (Bool(b), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #641 (line in Coconut source)

                    return (EventScalar("true" if b else "false", BoolTag(), PlainNoTag(), nothing), rest)  #642 (line in Coconut source)

        if not _coconut_match_check_9:  #644 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_8 == 2:  #644 (line in Coconut source)
                if _coconut_match_args_len == 2:  #644 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[1]  #644 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_113, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_113, _coconut.list) or _coconut.isinstance(_coconut_match_temp_113, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_113, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_113) == 2):  #644 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_113[0]  #644 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_temp_113[0]  #644 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_113[1]  #644 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_114, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number)):  #644 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_fields(_coconut_match_temp_114, Number, 'Number', 1)  # type: _coconut_matched_fields  #644 (line in Coconut source)
                            if _coconut_match_temp_115 is not None:  #644 (line in Coconut source)
                                if not _coconut_match_kwargs:  #644 (line in Coconut source)
                                    _coconut_match_check_9 = True  #644 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_115 is None:  #644 (line in Coconut source)
                                _coconut_match_check_9 = None  #644 (line in Coconut source)
                                _coconut_match_left_out_4 = (_coconut_match_temp_114, Number, 'Number', 1, ())  #644 (line in Coconut source)
                if _coconut_match_check_9:  #644 (line in Coconut source)
                    n = _coconut_match_set_name_n  #644 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #644 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_113, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_113, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_113, _coconut.str_like_types)):  #644 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (Number(_) as n, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #644 (line in Coconut source)

                    return (EventScalar(_written(None, "", n), IntTag(), PlainNoTag(), nothing), rest)  #645 (line in Coconut source)


        if not _coconut_match_check_9:  #648 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_8 == 2:  #648 (line in Coconut source)
                if _coconut_match_args_len == 2:  #648 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[1]  #648 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_116, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_116, _coconut.list) or _coconut.isinstance(_coconut_match_temp_116, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_116, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_116) == 2):  #648 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_116[0]  #648 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_116[1]  #648 (line in Coconut source)
                        if not _coconut_match_kwargs:  #648 (line in Coconut source)
                            _coconut_match_check_9 = True  #648 (line in Coconut source)
                if _coconut_match_check_9:  #648 (line in Coconut source)
                    event = _coconut_match_set_name_event  #648 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #648 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_116, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_116, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_116, _coconut.str_like_types)):  #648 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (event, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #648 (line in Coconut source)

                    return (T.cast(Event, event), rest)  #648 (line in Coconut source)



        if not _coconut_match_check_9:  #624 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_event', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_4)  #624 (line in Coconut source)




def _before(values: _coconut.typing.Sequence[Value], rest: _Todo) -> _Todo:  #651 (line in Coconut source)
    return reduce(  #651 (line in Coconut source)
        (lambda after, value: (value, after)), reversed(values), rest)  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before)  #651 (line in Coconut source)


__all__ = [  #656 (line in Coconut source)
    "ParseException",  #657 (line in Coconut source)
    "NonScalarKey",  #658 (line in Coconut source)
    "UnknownAlias",  #659 (line in Coconut source)
    "UnexpectedEvent",  #660 (line in Coconut source)
    "InvalidYaml",  #661 (line in Coconut source)
    "MultipleDocuments",  #662 (line in Coconut source)
    "AesonException",  #663 (line in Coconut source)
    "OtherParseException",  #664 (line in Coconut source)
    "NonStringKey",  #665 (line in Coconut source)
    "NonStringKeyAlias",  #666 (line in Coconut source)
    "CyclicIncludes",  #667 (line in Coconut source)
    "LoadSettingsException",  #668 (line in Coconut source)
    "prettyPrintParseException",  #669 (line in Coconut source)
    "Warning",  #670 (line in Coconut source)
    "DuplicateKey",  #671 (line in Coconut source)
    "decodeHelper",  #672 (line in Coconut source)
    "decodeHelper_",  #673 (line in Coconut source)
    "decodeAllHelper",  #674 (line in Coconut source)
    "decodeAllHelper_",  #675 (line in Coconut source)
    "textToValue",  #676 (line in Coconut source)
    "textToScientific",  #677 (line in Coconut source)
    "stringScalar",  #678 (line in Coconut source)
    "StringStyle",  #679 (line in Coconut source)
    "defaultStringStyle",  #680 (line in Coconut source)
    "isSpecialString",  #681 (line in Coconut source)
    "specialStrings",  #682 (line in Coconut source)
    "isNumeric",  #683 (line in Coconut source)
    "objToStream",  #684 (line in Coconut source)
    "objToEvents"]  #685 (line in Coconut source)

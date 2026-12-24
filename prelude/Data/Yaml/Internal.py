#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2d4a9bd0

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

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
        return type(self) is type(other) and self.args == other.args  #76 (line in Coconut source)


    def __hash__(self) -> int:  #78 (line in Coconut source)
        return hash((type(self), show(self.args)))  #78 (line in Coconut source)


    def __repr__(self) -> str:  #80 (line in Coconut source)
        return " ".join([type(self).__name__, *((map)((lambda x: f"({show(x)})"), self.args))])  #81 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #81 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #81 (line in Coconut source)

class NonScalarKey(ParseException):  #84 (line in Coconut source)
    def __str__(self) -> str:  #85 (line in Coconut source)
        return "Non scalar key"  #85 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #85 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #85 (line in Coconut source)

class UnknownAlias(ParseException):  #88 (line in Coconut source)
    """An alias to something that has no anchor before it."""  #89 (line in Coconut source)
    __match_args__ = ("name",)  #90 (line in Coconut source)

    def __init__(self, name: AnchorName) -> None:  #92 (line in Coconut source)
        super().__init__(name)  #93 (line in Coconut source)
        self.name = name  # NOQA (an exception's fields)  #94 (line in Coconut source)


    def __str__(self) -> str:  #96 (line in Coconut source)
        return f"Unknown alias `{self.name}`"  #96 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #96 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #96 (line in Coconut source)

class UnexpectedEvent(ParseException):  #99 (line in Coconut source)
    """An event that can't come where it is, and the one that should have."""  #100 (line in Coconut source)
    __match_args__ = ("received", "expected")  #101 (line in Coconut source)

    def __init__(self, received: Maybe[Event], expected: Maybe[Event]) -> None:  #103 (line in Coconut source)
        super().__init__(received, expected)  #104 (line in Coconut source)
        self.received = received  # NOQA (an exception's fields)  #105 (line in Coconut source)
        self.expected = expected  # NOQA (an exception's fields)  #106 (line in Coconut source)


    def __str__(self) -> str:  #108 (line in Coconut source)
        return f"Unexpected event: expected\n  {show(self.expected)}\nbut received\n  {show(self.received)}\n"  #109 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #109 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #109 (line in Coconut source)

class InvalidYaml(ParseException):  #112 (line in Coconut source)
    """Something that isn't YAML."""  #113 (line in Coconut source)
    __match_args__ = ("reason",)  #114 (line in Coconut source)

    def __init__(self, reason: Maybe[YamlException]) -> None:  #116 (line in Coconut source)
        super().__init__(reason)  #117 (line in Coconut source)
        self.reason = reason  # NOQA (an exception's fields)  #118 (line in Coconut source)


    def __str__(self) -> str:  #120 (line in Coconut source)
        _coconut_case_match_to_0 = self.reason  #121 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #122 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_sentinel  #122 (line in Coconut source)
            _coconut_match_set_name_context = _coconut_sentinel  #122 (line in Coconut source)
            _coconut_match_set_name_mark = _coconut_sentinel  #122 (line in Coconut source)
            problem = _coconut_sentinel  #122 (line in Coconut source)
            context = _coconut_sentinel  #122 (line in Coconut source)
            mark = _coconut_sentinel  #122 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #122 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #122 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, YamlParseException):  #122 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, YamlParseException, 'YamlParseException', 3)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_2[0]  #122 (line in Coconut source)
                        _coconut_match_set_name_context = _coconut_match_temp_2[1]  #122 (line in Coconut source)
                        _coconut_match_set_name_mark = _coconut_match_temp_2[2]  #122 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #122 (line in Coconut source)
        if _coconut_case_match_check_0:  #122 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #122 (line in Coconut source)
            context = _coconut_match_set_name_context  #122 (line in Coconut source)
            mark = _coconut_match_set_name_mark  #122 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #122 (line in Coconut source)
            return f"YAML parse exception at line {mark.yamlLine}, column {mark.yamlColumn}" + (  #123 (line in Coconut source)
                f",\n{context}" if context else ""  #124 (line in Coconut source)
                ) + f":\n{problem}"  #125 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #126 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_sentinel  #126 (line in Coconut source)
                problem = _coconut_sentinel  #126 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just):  #126 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #126 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3[0]  #126 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, YamlException):  #126 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, YamlException, 'YamlException', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #126 (line in Coconut source)
                            _coconut_match_set_name_problem = _coconut_match_temp_5[0]  #126 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_case_match_check_0:  #126 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #126 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
                return "YAML exception:\n" + problem  #126 (line in Coconut source)
        return "Unspecified YAML error"  #127 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #127 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #127 (line in Coconut source)

class MultipleDocuments(ParseException):  #130 (line in Coconut source)
    def __str__(self) -> str:  #131 (line in Coconut source)
        return "Multiple YAML documents encountered"  #131 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #131 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #131 (line in Coconut source)

class AesonException(ParseException):  #134 (line in Coconut source)
    """A document that's YAML, but not what was asked for."""  #135 (line in Coconut source)
    __match_args__ = ("message",)  #136 (line in Coconut source)

    def __init__(self, message: str) -> None:  #138 (line in Coconut source)
        super().__init__(message)  #139 (line in Coconut source)
        self.message = message  # NOQA (an exception's fields)  #140 (line in Coconut source)


    def __str__(self) -> str:  #142 (line in Coconut source)
        return "Aeson exception:\n" + self.message  #142 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #142 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #142 (line in Coconut source)

class OtherParseException(ParseException):  #145 (line in Coconut source)
    __match_args__ = ("reason",)  #146 (line in Coconut source)

    def __init__(self, reason: BaseException) -> None:  #148 (line in Coconut source)
        super().__init__(reason)  #149 (line in Coconut source)
        self.reason = reason  # NOQA (an exception's fields)  #150 (line in Coconut source)


    def __str__(self) -> str:  #152 (line in Coconut source)
        return f"Generic parse exception:\n{type(self.reason).__name__}: {self.reason}"  #152 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #152 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #152 (line in Coconut source)

class NonStringKey(ParseException):  #155 (line in Coconut source)
    """A mapping whose key is a sequence or a mapping, which JSON can't have."""  #156 (line in Coconut source)
    __match_args__ = ("path",)  #157 (line in Coconut source)

    def __init__(self, path: _coconut.typing.Sequence[JSONPathElement]) -> None:  #159 (line in Coconut source)
        super().__init__(path)  #160 (line in Coconut source)
        self.path = path  # NOQA (an exception's fields)  #161 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __str__(self) -> str:  #163 (line in Coconut source)
        return _coconut_tail_call_of(formatError)(self.path, "Non-string keys are not supported")  #163 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #163 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #163 (line in Coconut source)

class NonStringKeyAlias(ParseException):  #166 (line in Coconut source)
    __match_args__ = ("name", "value")  #167 (line in Coconut source)

    def __init__(self, name: AnchorName, value: Value) -> None:  #169 (line in Coconut source)
        super().__init__(name, value)  #170 (line in Coconut source)
        self.name = name  # NOQA (an exception's fields)  #171 (line in Coconut source)
        self.value = value  # NOQA (an exception's fields)  #172 (line in Coconut source)


    def __str__(self) -> str:  #174 (line in Coconut source)
        return f"Non-string key alias:\n  Anchor name: {self.name}\n  Value: {show(self.value)}\n"  #174 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #174 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #174 (line in Coconut source)

class CyclicIncludes(ParseException):  #177 (line in Coconut source)
    def __str__(self) -> str:  #178 (line in Coconut source)
        return "Cyclic includes"  #178 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #178 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #178 (line in Coconut source)

class LoadSettingsException(ParseException):  #181 (line in Coconut source)
    __match_args__ = ("path", "reason")  #182 (line in Coconut source)

    def __init__(self, path: str, reason: ParseException) -> None:  #184 (line in Coconut source)
        super().__init__(path, reason)  #185 (line in Coconut source)
        self.path = path  # NOQA (an exception's fields)  #186 (line in Coconut source)
        self.reason = reason  # NOQA (an exception's fields)  #187 (line in Coconut source)


    def __str__(self) -> str:  #189 (line in Coconut source)
        return f"Could not parse file as YAML: {self.path}\n{self.reason}"  #189 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #189 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #189 (line in Coconut source)

def prettyPrintParseException(exc: ParseException) -> str:  #192 (line in Coconut source)
    """
    prettyPrintParseException :: ParseException -> String
    -- which str does too
    """  #196 (line in Coconut source)
    return str(exc)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyPrintParseException)  #192 (line in Coconut source)


class DuplicateKey(_coconut.typing.NamedTuple("DuplicateKey", [("path", '_coconut.typing.Sequence[JSONPathElement]')])):  #200 (line in Coconut source)
    """
    data Warning = DuplicateKey JSONPath
    -- a key that a mapping has more than once; the last one counts
    """  #204 (line in Coconut source)


    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('path',)  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        path: _coconut.typing.Sequence[JSONPathElement]  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #200 (line in Coconut source)

if TYPE_CHECKING:  #207 (line in Coconut source)
    Warning = _coconut.TypeAliasType("Warning", 'DuplicateKey')  # type: _coconut.typing.TypeAlias  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    Warning = _coconut_type_alias('Warning', 'DuplicateKey', _coconut.globals())  #207 (line in Coconut source)



# Decoding: a fold over the events, whose state has a frame for each
#  collection that isn't finished yet.


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  # a list whose last element is on the outside  #214 (line in Coconut source)
if TYPE_CHECKING:  # a list whose last element is on the outside  #214 (line in Coconut source)
    _Reversed = _coconut.TypeAliasType("_Reversed", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_0])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  # a list whose last element is on the outside  #214 (line in Coconut source)
else:  # a list whose last element is on the outside  #214 (line in Coconut source)
    _Reversed = _coconut_type_alias('_Reversed', '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_0])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  # a list whose last element is on the outside  #214 (line in Coconut source)



class _Items(_coconut.typing.NamedTuple("_Items", [("anchor", 'Anchor'), ("items", '_Reversed[Value]'), ("count", 'int')])):  #217 (line in Coconut source)
    """A sequence so far."""  #218 (line in Coconut source)


    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ('anchor', 'items', 'count')  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        anchor: Anchor  #217 (line in Coconut source)
        items: _Reversed[Value]  #217 (line in Coconut source)
        count: int  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anchor, items, count,) = _coconut.data_field_getters(3)  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anchor', 'items', 'count'))  #217 (line in Coconut source)

class _Pairs(_coconut.typing.NamedTuple("_Pairs", [("anchor", 'Anchor'), ("pairs", '_Reversed[(_coconut.typing.Tuple[str, Value])]'), ("key", '_coconut.typing.Optional[str]')])):  #221 (line in Coconut source)
    """A mapping so far, and the key whose value comes next."""  #222 (line in Coconut source)


    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('anchor', 'pairs', 'key')  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        anchor: Anchor  #221 (line in Coconut source)
        pairs: _Reversed[(_coconut.typing.Tuple[str, Value])]  #221 (line in Coconut source)
        key: _coconut.typing.Optional[str]  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anchor, pairs, key,) = _coconut.data_field_getters(3)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anchor', 'pairs', 'key'))  #221 (line in Coconut source)

class _Decoding(_coconut.typing.NamedTuple("_Decoding", [("frames", '_Reversed[_coconut.typing.Union[_Items, _Pairs]]'), ("documents", '_Reversed[Value]'), ("anchors", 'frozendict[AnchorName, Value]'), ("warnings", 'T.Tuple[Warning, ...]')])):  #225 (line in Coconut source)
    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ('frames', 'documents', 'anchors', 'warnings')  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        frames: _Reversed[_coconut.typing.Union[_Items, _Pairs]]  #225 (line in Coconut source)
        documents: _Reversed[Value]  #225 (line in Coconut source)
        anchors: frozendict[AnchorName, Value]  #225 (line in Coconut source)
        warnings: T.Tuple[Warning, ...]  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (frames, documents, anchors, warnings,) = _coconut.data_field_getters(4)  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('frames', 'documents', 'anchors', 'warnings'))  #225 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #233 (line in Coconut source)

def _in_order(xs: _Reversed[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #233 (line in Coconut source)
    return list(unfold((lambda rest: None if rest is None else (rest[1], rest[0])), xs))[::-1]  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #233 (line in Coconut source)


def _path(frames: _Reversed[_coconut.typing.Union[_Items, _Pairs]]) -> T.List[JSONPathElement]:  #237 (line in Coconut source)
    return [  #238 (line in Coconut source)
        Index(frame.count) if (isinstance)(frame, _Items) else Key(("" if (__coconut_none_coalesce_0__ := frame.key) is None else __coconut_none_coalesce_0__))  #239 (line in Coconut source)
        for frame in _in_order(frames)]  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #237 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _decode_event(d: _Decoding, event: Event) -> _Decoding:  #244 (line in Coconut source)
    return _coconut_tail_call_of(_decoded)(d, event, d.frames)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_event)  #244 (line in Coconut source)


if TYPE_CHECKING:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    def _decoded(d: _Decoding, event: Event, frames: _Reversed[_coconut.typing.Union[_Items, _Pairs]]) -> _Decoding:  #247 (line in Coconut source)
        """The state after an event."""  #247 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, EventAlias, 'EventAlias', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, EventMappingEnd, 'EventMappingEnd', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #262 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EventAlias, 'EventAlias', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, EventSequenceStart, 'EventSequenceStart', 3)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, EventMappingStart, 'EventMappingStart', 3)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, EventSequenceEnd, 'EventSequenceEnd', 0)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EventStreamStart, 'EventStreamStart', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, EventDocumentStart, 'EventDocumentStart', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, EventDocumentEnd, 'EventDocumentEnd', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, EventStreamEnd, 'EventStreamEnd', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_item_0 = frames  #251 (line in Coconut source)
        if _coconut.isinstance(event, EventScalar) and _coconut.bool():  #251 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #251 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #251 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Pairs)  #251 (line in Coconut source)
            assert _coconut_case_item_1.key is None  #251 (line in Coconut source)
            _coconut_case_text_0 = _coconut.fields_of(EventScalar)(event)[0]  #251 (line in Coconut source)
            _coconut_case_tag_0 = _coconut.fields_of(EventScalar)(event)[1]  #251 (line in Coconut source)
            _coconut_case_style_0 = _coconut.fields_of(EventScalar)(event)[2]  #251 (line in Coconut source)
            _coconut_case_anchor_0 = _coconut.fields_of(EventScalar)(event)[3]  #251 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #251 (line in Coconut source)
            _coconut_case_outer_0 = _coconut_case_item_1.anchor  #251 (line in Coconut source)
            _coconut_case_pairs_0 = _coconut_case_item_1.pairs  #251 (line in Coconut source)
            return _named(d, _coconut_case_anchor_0, textToValue(_coconut_case_style_0, _coconut_case_tag_0, _coconut_case_text_0))._replace(frames=(_coconut_case_rest_0, _Pairs(_coconut_case_outer_0, _coconut_case_pairs_0, _coconut_case_text_0)))  #252 (line in Coconut source)
        _coconut_case_item_2 = frames  #253 (line in Coconut source)
        if _coconut.isinstance(event, EventAlias) and _coconut.bool():  #253 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #253 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #253 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #253 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _Pairs)  #253 (line in Coconut source)
            assert _coconut_case_item_3.key is None  #253 (line in Coconut source)
            _coconut_case_name_0 = _coconut.fields_of(EventAlias)(event)[0]  #253 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #253 (line in Coconut source)
            _coconut_case_outer_1 = _coconut_case_item_3.anchor  #253 (line in Coconut source)
            _coconut_case_pairs_1 = _coconut_case_item_3.pairs  #253 (line in Coconut source)
            return d._replace(frames=(_coconut_case_rest_1, _Pairs(_coconut_case_outer_1, _coconut_case_pairs_1, _alias_key(_coconut_case_name_0, _aliased(d, _coconut_case_name_0)))))  #254 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(EventMappingEnd, _coconut.typing.cast(EventMappingEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #255 (line in Coconut source)
        _coconut_case_item_4 = frames  #255 (line in Coconut source)
        if _coconut.is_instance(event, _coconut_case_instance_0) and _coconut.bool():  #255 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #255 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #255 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #255 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _Pairs)  #255 (line in Coconut source)
            assert _coconut_case_item_5.key is None  #255 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #255 (line in Coconut source)
            _coconut_case_anchor_1 = _coconut_case_item_5.anchor  #255 (line in Coconut source)
            _coconut_case_pairs_2 = _coconut_case_item_5.pairs  #255 (line in Coconut source)
            fields, repeated = _object(_in_order(_coconut_case_pairs_2))  #256 (line in Coconut source)
            again = tuple((DuplicateKey([*_path(_coconut_case_rest_2), Key(key)]) for key in repeated))  #257 (line in Coconut source)
            return _with_value(d._replace(frames=_coconut_case_rest_2, warnings=d.warnings + again), _coconut_case_anchor_1, Object(fields))  #258 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2 and _coconut.bool():  #259 (line in Coconut source)
            _coconut_case_item_6 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #259 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _Pairs)  #259 (line in Coconut source)
            assert _coconut_case_item_6.key is None  #259 (line in Coconut source)
            _coconut_case_rest_3 = frames[0]  # pyright: ignore[reportGeneralTypeIssues]  #259 (line in Coconut source)
            raise NonStringKey(_path(_coconut_case_rest_3))  #260 (line in Coconut source)
# where a value does
        if _coconut.isinstance(event, EventScalar):  #262 (line in Coconut source)
            _coconut_case_text_1 = _coconut.fields_of(EventScalar)(event)[0]  #262 (line in Coconut source)
            _coconut_case_tag_1 = _coconut.fields_of(EventScalar)(event)[1]  #262 (line in Coconut source)
            _coconut_case_style_1 = _coconut.fields_of(EventScalar)(event)[2]  #262 (line in Coconut source)
            _coconut_case_anchor_2 = _coconut.fields_of(EventScalar)(event)[3]  #262 (line in Coconut source)
            return _with_value(d, _coconut_case_anchor_2, textToValue(_coconut_case_style_1, _coconut_case_tag_1, _coconut_case_text_1))  #262 (line in Coconut source)
        if _coconut.isinstance(event, EventAlias):  #263 (line in Coconut source)
            _coconut_case_name_1 = _coconut.fields_of(EventAlias)(event)[0]  #263 (line in Coconut source)
            return _with_value(d, nothing, _aliased(d, _coconut_case_name_1))  #263 (line in Coconut source)
        if _coconut.isinstance(event, EventSequenceStart):  #264 (line in Coconut source)
            _coconut_case_frames_0 = _coconut_sentinel  #264 (line in Coconut source)
            _coconut_case_anchor_3 = _coconut.fields_of(EventSequenceStart)(event)[2]  #264 (line in Coconut source)
            return d._replace(frames=(_coconut_case_frames_0, _Items(_coconut_case_anchor_3, None, 0)))  #264 (line in Coconut source)
        if _coconut.isinstance(event, EventMappingStart):  #265 (line in Coconut source)
            _coconut_case_frames_1 = _coconut_sentinel  #265 (line in Coconut source)
            _coconut_case_anchor_4 = _coconut.fields_of(EventMappingStart)(event)[2]  #265 (line in Coconut source)
            return d._replace(frames=(_coconut_case_frames_1, _Pairs(_coconut_case_anchor_4, None, None)))  #265 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(EventSequenceEnd, _coconut.typing.cast(EventSequenceEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #266 (line in Coconut source)
        _coconut_case_item_7 = frames  #266 (line in Coconut source)
        if _coconut.is_instance(event, _coconut_case_instance_1) and _coconut.bool():  #266 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #266 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #266 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #266 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _Items)  #266 (line in Coconut source)
            _coconut_case_rest_4 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #266 (line in Coconut source)
            _coconut_case_anchor_5 = _coconut_case_item_8.anchor  #266 (line in Coconut source)
            items = _coconut_case_item_8.items  #266 (line in Coconut source)
            return _with_value(d._replace(frames=_coconut_case_rest_4), _coconut_case_anchor_5, Array(tuple(_in_order(items))))  #267 (line in Coconut source)
        _coconut_case_item_9 = event  #268 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(EventStreamStart, _coconut.typing.cast(EventStreamStart, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(EventDocumentStart, _coconut.typing.cast(EventDocumentStart, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(EventDocumentEnd, _coconut.typing.cast(EventDocumentEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(EventStreamEnd, _coconut.typing.cast(EventStreamEnd, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        if frames is None and _coconut.bool():  #268 (line in Coconut source)
            assert (_coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_2) or _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_3) or _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_4) or _coconut.is_instance(_coconut_case_item_9, _coconut_case_instance_5))  #268 (line in Coconut source)
            return d  #268 (line in Coconut source)
        _coconut_case_event_0 = _coconut_sentinel  #269 (line in Coconut source)
        raise UnexpectedEvent(Just(_coconut_case_event_0), nothing)  #270 (line in Coconut source)


else:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    @_coconut_match_params('0 d, event, frames', {"d": '_Decoding', "event": 'Event', "frames": '_Reversed[_coconut.typing.Union[_Items, _Pairs]]', "return": '_Decoding'})  #248 (line in Coconut source)
    def _decoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)
        """The state after an event."""  #247 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #247 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #247 (line in Coconut source)
        if not _coconut_match_check_0:  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #251 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #251 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #251 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #251 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, EventScalar)) and ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #251 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #251 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_7[0]  #251 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7[1]  #251 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut.isinstance(_coconut_match_temp_9, _Pairs)):  #251 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_8[0]  #251 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_8[1]  #251 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_8[2]  #251 (line in Coconut source)
                        _coconut_match_set_name_anchor = _coconut_match_temp_8[3]  #251 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Pairs and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, _Pairs, '_Pairs', 3)  #251 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_10[2] is None):  #251 (line in Coconut source)
                            _coconut_match_set_name_outer = _coconut_match_temp_10[0]  #251 (line in Coconut source)
                            _coconut_match_set_name_pairs = _coconut_match_temp_10[1]  #251 (line in Coconut source)
                            if not _coconut_match_kwargs:  #251 (line in Coconut source)
                                _coconut_match_check_0 = True  #251 (line in Coconut source)
            if _coconut_match_check_0:  #251 (line in Coconut source)
                d = _coconut_match_set_name_d  #251 (line in Coconut source)
                text = _coconut_match_set_name_text  #251 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #251 (line in Coconut source)
                style = _coconut_match_set_name_style  #251 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #251 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #251 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #251 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #251 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #251 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _decoded:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #251 (line in Coconut source)

                return _coconut_tail_call_of(_named(d, anchor, textToValue(style, tag, text))._replace)(frames=(rest, _Pairs(outer, pairs, text)))  #252 (line in Coconut source)

        if not _coconut_match_check_0:  #253 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #253 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #253 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #253 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #253 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_11, EventAlias)) and ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #253 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, EventAlias, 'EventAlias', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_12[0]  #253 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12[1]  #253 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut.isinstance(_coconut_match_temp_14, _Pairs)):  #253 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_13[0]  #253 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Pairs and _coconut.len(_coconut_match_temp_14) == 3 else _coconut_match_data_fields(_coconut_match_temp_14, _Pairs, '_Pairs', 3)  #253 (line in Coconut source)
                        if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_15[2] is None):  #253 (line in Coconut source)
                            _coconut_match_set_name_outer = _coconut_match_temp_15[0]  #253 (line in Coconut source)
                            _coconut_match_set_name_pairs = _coconut_match_temp_15[1]  #253 (line in Coconut source)
                            if not _coconut_match_kwargs:  #253 (line in Coconut source)
                                _coconut_match_check_0 = True  #253 (line in Coconut source)
            if _coconut_match_check_0:  #253 (line in Coconut source)
                d = _coconut_match_set_name_d  #253 (line in Coconut source)
                name = _coconut_match_set_name_name  #253 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #253 (line in Coconut source)
                outer = _coconut_match_set_name_outer  #253 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #253 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #253 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _decoded:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #253 (line in Coconut source)

                return _coconut_tail_call_of(d._replace)(frames=(rest, _Pairs(outer, pairs, _alias_key(name, _aliased(d, name)))))  #254 (line in Coconut source)

        if not _coconut_match_check_0:  #255 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #255 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #255 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #255 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #255 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_16, EventMappingEnd)) and ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #255 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, EventMappingEnd, 'EventMappingEnd', 0)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_17[0]  #255 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17[1]  #255 (line in Coconut source)
                    if (_coconut_match_temp_18 is not None) and (_coconut.isinstance(_coconut_match_temp_19, _Pairs)):  #255 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Pairs and _coconut.len(_coconut_match_temp_19) == 3 else _coconut_match_data_fields(_coconut_match_temp_19, _Pairs, '_Pairs', 3)  #255 (line in Coconut source)
                        if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_20[2] is None):  #255 (line in Coconut source)
                            _coconut_match_set_name_anchor = _coconut_match_temp_20[0]  #255 (line in Coconut source)
                            _coconut_match_set_name_pairs = _coconut_match_temp_20[1]  #255 (line in Coconut source)
                            if not _coconut_match_kwargs:  #255 (line in Coconut source)
                                _coconut_match_check_0 = True  #255 (line in Coconut source)
            if _coconut_match_check_0:  #255 (line in Coconut source)
                d = _coconut_match_set_name_d  #255 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #255 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #255 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #255 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #255 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _decoded:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)

                fields, repeated = _object(_in_order(pairs))  #256 (line in Coconut source)
                again = tuple((DuplicateKey([*_path(rest), Key(key)]) for key in repeated))  #257 (line in Coconut source)
                return _coconut_tail_call_of(_with_value)(d._replace(frames=rest, warnings=d.warnings + again), anchor, Object(fields))  #258 (line in Coconut source)

        if not _coconut_match_check_0:  #259 (line in Coconut source)
            if _coconut_match_args_len == 3:  #259 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #259 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #259 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_21[0]  #259 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21[1]  #259 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, _Pairs):  #259 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Pairs and _coconut.len(_coconut_match_temp_22) == 3 else _coconut_match_data_fields(_coconut_match_temp_22, _Pairs, '_Pairs', 3)  #259 (line in Coconut source)
                        if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_23[2] is None):  #259 (line in Coconut source)
                            if not _coconut_match_kwargs:  #259 (line in Coconut source)
                                _coconut_match_check_0 = True  #259 (line in Coconut source)
            if _coconut_match_check_0:  #259 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #259 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #259 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _decoded:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #259 (line in Coconut source)

                raise NonStringKey(_path(rest))  #260 (line in Coconut source)


        if not _coconut_match_check_0:  #262 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #262 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #262 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, EventScalar):  #262 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #262 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_25[0]  #262 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_25[1]  #262 (line in Coconut source)
                        _coconut_match_set_name_style = _coconut_match_temp_25[2]  #262 (line in Coconut source)
                        _coconut_match_set_name_anchor = _coconut_match_temp_25[3]  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_0 = True  #262 (line in Coconut source)
            if _coconut_match_check_0:  #262 (line in Coconut source)
                d = _coconut_match_set_name_d  #262 (line in Coconut source)
                text = _coconut_match_set_name_text  #262 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #262 (line in Coconut source)
                style = _coconut_match_set_name_style  #262 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #262 (line in Coconut source)

                return _coconut_tail_call_of(_with_value)(d, anchor, textToValue(style, tag, text))  #262 (line in Coconut source)

        if not _coconut_match_check_0:  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, EventAlias):  #263 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, EventAlias, 'EventAlias', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #263 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_27[0]  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_0 = True  #263 (line in Coconut source)
            if _coconut_match_check_0:  #263 (line in Coconut source)
                d = _coconut_match_set_name_d  #263 (line in Coconut source)
                name = _coconut_match_set_name_name  #263 (line in Coconut source)

                return _coconut_tail_call_of(_with_value)(d, nothing, _aliased(d, name))  #263 (line in Coconut source)

        if not _coconut_match_check_0:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("frames" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #264 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("frames")  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, EventSequenceStart):  #264 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, EventSequenceStart, 'EventSequenceStart', 3)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    _coconut_match_set_name_frames = _coconut_match_temp_29  #264 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #264 (line in Coconut source)
                        _coconut_match_set_name_anchor = _coconut_match_temp_30[2]  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_0 = True  #264 (line in Coconut source)
            if _coconut_match_check_0:  #264 (line in Coconut source)
                d = _coconut_match_set_name_d  #264 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #264 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #264 (line in Coconut source)

                return _coconut_tail_call_of(d._replace)(frames=(frames, _Items(anchor, None, 0)))  #264 (line in Coconut source)

        if not _coconut_match_check_0:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("frames" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #265 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #265 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("frames")  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, EventMappingStart):  #265 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, EventMappingStart, 'EventMappingStart', 3)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                    _coconut_match_set_name_frames = _coconut_match_temp_32  #265 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #265 (line in Coconut source)
                        _coconut_match_set_name_anchor = _coconut_match_temp_33[2]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_0 = True  #265 (line in Coconut source)
            if _coconut_match_check_0:  #265 (line in Coconut source)
                d = _coconut_match_set_name_d  #265 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #265 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #265 (line in Coconut source)

                return _coconut_tail_call_of(d._replace)(frames=(frames, _Pairs(anchor, None, None)))  #265 (line in Coconut source)

        if not _coconut_match_check_0:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #266 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #266 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #266 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #266 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #266 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_34, EventSequenceEnd)) and ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #266 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, EventSequenceEnd, 'EventSequenceEnd', 0)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_35[0]  #266 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_35[1]  #266 (line in Coconut source)
                    if (_coconut_match_temp_36 is not None) and (_coconut.isinstance(_coconut_match_temp_37, _Items)):  #266 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is _Items and _coconut.len(_coconut_match_temp_37) == 3 else _coconut_match_data_fields(_coconut_match_temp_37, _Items, '_Items', 3)  #266 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #266 (line in Coconut source)
                            _coconut_match_set_name_anchor = _coconut_match_temp_38[0]  #266 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_38[1]  #266 (line in Coconut source)
                            if not _coconut_match_kwargs:  #266 (line in Coconut source)
                                _coconut_match_check_0 = True  #266 (line in Coconut source)
            if _coconut_match_check_0:  #266 (line in Coconut source)
                d = _coconut_match_set_name_d  #266 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #266 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #266 (line in Coconut source)
                items = _coconut_match_set_name_items  #266 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #266 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _decoded:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #266 (line in Coconut source)

                return _coconut_tail_call_of(_with_value)(d._replace(frames=rest), anchor, Array(tuple(_in_order(items))))  #267 (line in Coconut source)

        if not _coconut_match_check_0:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                if _coconut_match_args[2] is None:  #268 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #268 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #268 (line in Coconut source)
                    if not _coconut_match_kwargs:  #268 (line in Coconut source)
                        _coconut_match_check_0 = True  #268 (line in Coconut source)
            if _coconut_match_check_0:  #268 (line in Coconut source)
                _coconut_match_check_0 = False  #268 (line in Coconut source)
                if not _coconut_match_check_0:  #268 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, EventStreamStart):  #268 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, EventStreamStart, 'EventStreamStart', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #268 (line in Coconut source)
                            _coconut_match_check_0 = True  #268 (line in Coconut source)

                if not _coconut_match_check_0:  #268 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_39  #268 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, EventDocumentStart):  #268 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, EventDocumentStart, 'EventDocumentStart', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #268 (line in Coconut source)
                            _coconut_match_check_0 = True  #268 (line in Coconut source)

                if not _coconut_match_check_0:  #268 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_39  #268 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, EventDocumentEnd):  #268 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, EventDocumentEnd, 'EventDocumentEnd', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #268 (line in Coconut source)
                            _coconut_match_check_0 = True  #268 (line in Coconut source)

                if not _coconut_match_check_0:  #268 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_39  #268 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_45, EventStreamEnd):  #268 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, EventStreamEnd, 'EventStreamEnd', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                        if _coconut_match_temp_46 is not None:  #268 (line in Coconut source)
                            _coconut_match_check_0 = True  #268 (line in Coconut source)


            if _coconut_match_check_0:  #268 (line in Coconut source)
                d = _coconut_match_set_name_d  #268 (line in Coconut source)

                return d  #268 (line in Coconut source)

        if not _coconut_match_check_0:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("event" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_args[1]  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_0 = True  #269 (line in Coconut source)
            if _coconut_match_check_0:  #269 (line in Coconut source)
                event = _coconut_match_set_name_event  #269 (line in Coconut source)

                raise UnexpectedEvent(Just(event), nothing)  #270 (line in Coconut source)



        if _coconut_match_check_0 is False:  #247 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decoded:', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)




if TYPE_CHECKING:  #273 (line in Coconut source)
    def _alias_key(name: AnchorName, value: Value) -> str:  #273 (line in Coconut source)
        """The key that an alias stands for."""  #273 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
        if _coconut.isinstance(value, String):  #276 (line in Coconut source)
            text = _coconut.fields_of(String)(value)[0]  #276 (line in Coconut source)
            return text  #276 (line in Coconut source)
        raise NonStringKeyAlias(name, value)  #278 (line in Coconut source)


else:  #273 (line in Coconut source)
    @_coconut_match_params('0 name, value', {"name": 'AnchorName', "value": 'Value', "return": 'str'})  #273 (line in Coconut source)
    def _alias_key(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)
        """The key that an alias stands for."""  #273 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        if not _coconut_match_check_1:  #276 (line in Coconut source)
            if _coconut_match_args_len == 2:  #276 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1]  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, String):  #276 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, String, 'String', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_48[0]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_1 = True  #276 (line in Coconut source)
            if _coconut_match_check_1:  #276 (line in Coconut source)
                text = _coconut_match_set_name_text  #276 (line in Coconut source)

                return text  #276 (line in Coconut source)

        if not _coconut_match_check_1:  #277 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #277 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #277 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_49  #277 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_50  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_1 = True  #277 (line in Coconut source)
            if _coconut_match_check_1:  #277 (line in Coconut source)
                name = _coconut_match_set_name_name  #277 (line in Coconut source)
                value = _coconut_match_set_name_value  #277 (line in Coconut source)

                raise NonStringKeyAlias(name, value)  #278 (line in Coconut source)



        if _coconut_match_check_1 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alias_key:', _coconut_match_args, _coconut_match_kwargs)  #273 (line in Coconut source)




def _aliased(d: _Decoding, name: AnchorName) -> Value:  #281 (line in Coconut source)
    if name not in d.anchors:  #282 (line in Coconut source)
        raise UnknownAlias(name)  #283 (line in Coconut source)
    return d.anchors[name]  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_aliased)  #281 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _named(d: _Decoding, anchor: Anchor, value: Value) -> _Decoding:  #287 (line in Coconut source)
    if (isinstance)(anchor, Just):  #288 (line in Coconut source)
        return _coconut_tail_call_of(d._replace)(anchors=d.anchors | {anchor.x: value})  #288 (line in Coconut source)
    return d  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #287 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _with_value(d: _Decoding, anchor: Anchor, value: Value) -> _Decoding:  #291 (line in Coconut source)
    """Adds a value to the innermost collection, or to the documents."""  #292 (line in Coconut source)
    return _coconut_tail_call_of(_inside)(_named(d, anchor, value), d.frames, value)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_value)  #291 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def _inside(d: _Decoding, frames: _Reversed[_coconut.typing.Union[_Items, _Pairs]], value: Value) -> _Decoding:  #296 (line in Coconut source)

        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2 and _coconut.bool():  #298 (line in Coconut source)
            _coconut_case_item_10 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #298 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _Items)  #298 (line in Coconut source)
            _coconut_case_rest_5 = frames[0]  # pyright: ignore[reportGeneralTypeIssues]  #298 (line in Coconut source)
            _coconut_case_anchor_6 = _coconut_case_item_10.anchor  #298 (line in Coconut source)
            items = _coconut_case_item_10.items  #298 (line in Coconut source)
            n = _coconut_case_item_10.count  #298 (line in Coconut source)
            return d._replace(frames=(_coconut_case_rest_5, _Items(_coconut_case_anchor_6, (items, value), n + 1)))  #299 (line in Coconut source)
        if _coconut.isinstance(frames, _coconut.abc.Sequence) and not _coconut.isinstance(frames, (_coconut.str, _coconut.bytes)) and _coconut.len(frames) == 2 and _coconut.bool():  #300 (line in Coconut source)
            _coconut_case_item_11 = frames[1]  # pyright: ignore[reportGeneralTypeIssues]  #300 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _Pairs)  #300 (line in Coconut source)
            _coconut_case_rest_6 = frames[0]  # pyright: ignore[reportGeneralTypeIssues]  #300 (line in Coconut source)
            _coconut_case_anchor_7 = _coconut_case_item_11.anchor  #300 (line in Coconut source)
            pairs = _coconut_case_item_11.pairs  #300 (line in Coconut source)
            key = _coconut_case_item_11.key  #300 (line in Coconut source)
            return d._replace(frames=(_coconut_case_rest_6, _Pairs(_coconut_case_anchor_7, (pairs, (("" if key is None else key), value)), None)))  #301 (line in Coconut source)
        return d._replace(documents=(d.documents, value))  #302 (line in Coconut source)


else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('2 d, frames, value', {"d": '_Decoding', "frames": '_Reversed[_coconut.typing.Union[_Items, _Pairs]]', "value": 'Value', "return": '_Decoding'})  #297 (line in Coconut source)
    def _inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #296 (line in Coconut source)
        if not _coconut_match_check_2:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #298 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1]  #298 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #298 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_51) == 2):  #298 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_51[0]  #298 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_51[1]  #298 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_52  #298 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, _Items):  #298 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is _Items and _coconut.len(_coconut_match_temp_53) == 3 else _coconut_match_data_fields(_coconut_match_temp_53, _Items, '_Items', 3)  #298 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #298 (line in Coconut source)
                            _coconut_match_set_name_anchor = _coconut_match_temp_54[0]  #298 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_54[1]  #298 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_54[2]  #298 (line in Coconut source)
                            if not _coconut_match_kwargs:  #298 (line in Coconut source)
                                _coconut_match_check_2 = True  #298 (line in Coconut source)
            if _coconut_match_check_2:  #298 (line in Coconut source)
                d = _coconut_match_set_name_d  #298 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #298 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #298 (line in Coconut source)
                items = _coconut_match_set_name_items  #298 (line in Coconut source)
                n = _coconut_match_set_name_n  #298 (line in Coconut source)
                value = _coconut_match_set_name_value  #298 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)):  #298 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _inside:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #298 (line in Coconut source)

                return _coconut_tail_call_of(d._replace)(frames=(rest, _Items(anchor, (items, value), n + 1)))  #299 (line in Coconut source)

        if not _coconut_match_check_2:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #300 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #300 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #300 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) == 2):  #300 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_55[0]  #300 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_55[1]  #300 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_56  #300 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, _Pairs):  #300 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is _Pairs and _coconut.len(_coconut_match_temp_57) == 3 else _coconut_match_data_fields(_coconut_match_temp_57, _Pairs, '_Pairs', 3)  #300 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #300 (line in Coconut source)
                            _coconut_match_set_name_anchor = _coconut_match_temp_58[0]  #300 (line in Coconut source)
                            _coconut_match_set_name_pairs = _coconut_match_temp_58[1]  #300 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_58[2]  #300 (line in Coconut source)
                            if not _coconut_match_kwargs:  #300 (line in Coconut source)
                                _coconut_match_check_2 = True  #300 (line in Coconut source)
            if _coconut_match_check_2:  #300 (line in Coconut source)
                d = _coconut_match_set_name_d  #300 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #300 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #300 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #300 (line in Coconut source)
                key = _coconut_match_set_name_key  #300 (line in Coconut source)
                value = _coconut_match_set_name_value  #300 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #300 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _inside:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #300 (line in Coconut source)

                return _coconut_tail_call_of(d._replace)(frames=(rest, _Pairs(anchor, (pairs, (("" if key is None else key), value)), None)))  #301 (line in Coconut source)

        if not _coconut_match_check_2:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #302 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #302 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_59  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_2 = True  #302 (line in Coconut source)
            if _coconut_match_check_2:  #302 (line in Coconut source)
                d = _coconut_match_set_name_d  #302 (line in Coconut source)
                value = _coconut_match_set_name_value  #302 (line in Coconut source)

                return _coconut_tail_call_of(d._replace)(documents=(d.documents, value))  #302 (line in Coconut source)



        if _coconut_match_check_2 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inside:', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




def _object(pairs: T.List[(_coconut.typing.Tuple[str, Value])]) -> (_coconut.typing.Tuple[frozendict[str, Value], T.List[str]]):  #305 (line in Coconut source)
    """The fields that a mapping has, and the keys that it repeats."""  #306 (line in Coconut source)
    fields = frozendict(pairs)  #307 (line in Coconut source)
    if len(fields) == len(pairs) and "<<" not in fields:  #308 (line in Coconut source)
        return fields, []  #309 (line in Coconut source)
    start: (_coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]]) = (frozendict(), frozenset(), [])  #310 (line in Coconut source)
    merged, _, repeated = reduce(_with_pair, pairs, start)  #311 (line in Coconut source)
    return merged, repeated  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_object)  #305 (line in Coconut source)


if TYPE_CHECKING:  #315 (line in Coconut source)
    @_coconut_tco  #315 (line in Coconut source)
    def _with_pair(state: (_coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]]), pair: (_coconut.typing.Tuple[str, Value])) -> (_coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]]):  #315 (line in Coconut source)
        """
    Adds a field, where <<: *other adds the ones of another mapping that
    aren't here already, and that can be replaced later.
    """  #315 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #315 (line in Coconut source)
            if _coconut.isinstance(state, _coconut.tuple) and _coconut.len(state) == 3:  #315 (line in Coconut source)
                if _coconut.isinstance(pair, _coconut.tuple) and _coconut.len(pair) == 2:  #315 (line in Coconut source)
                    pass  #315 (line in Coconut source)
                else:  #315 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(pair, pair if not _coconut.isinstance(pair, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #315 (line in Coconut source)
            else:  #315 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(state, state if not _coconut.isinstance(state, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #315 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
        _coconut_case_item_12 = state  #323 (line in Coconut source)
        _coconut_case_item_13 = pair  #323 (line in Coconut source)
        if _coconut.bool():  #323 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence)  #323 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 3  #323 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence)  #323 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 2  #323 (line in Coconut source)
            _coconut_case_item_14 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #323 (line in Coconut source)
            assert _coconut_case_item_14 == "<<"  #323 (line in Coconut source)
            _coconut_case_item_15 = _coconut_case_item_13[1]  # pyright: ignore[reportGeneralTypeIssues]  #323 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, Object)  #323 (line in Coconut source)
            _coconut_case_fields_15 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #323 (line in Coconut source)
            _coconut_case_repeated_0 = _coconut_case_item_12[2]  # pyright: ignore[reportGeneralTypeIssues]  #323 (line in Coconut source)
            items = _coconut.fields_of(Object)(_coconut_case_item_15)[0]  #323 (line in Coconut source)
            return _merge(_coconut_case_fields_15, items, _coconut_case_repeated_0)  #323 (line in Coconut source)
        _coconut_case_item_16 = state  #324 (line in Coconut source)
        _coconut_case_item_17 = pair  #324 (line in Coconut source)
        if _coconut.bool():  #324 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #324 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 3  #324 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #324 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 2  #324 (line in Coconut source)
            _coconut_case_item_18 = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #324 (line in Coconut source)
            assert _coconut_case_item_18 == "<<"  #324 (line in Coconut source)
            _coconut_case_item_19 = _coconut_case_item_17[1]  # pyright: ignore[reportGeneralTypeIssues]  #324 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, Array)  #324 (line in Coconut source)
            _coconut_case_fields_16 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #324 (line in Coconut source)
            _coconut_case_repeated_1 = _coconut_case_item_16[2]  # pyright: ignore[reportGeneralTypeIssues]  #324 (line in Coconut source)
            elems = _coconut.fields_of(Array)(_coconut_case_item_19)[0]  #324 (line in Coconut source)
            others = [elem.items for elem in elems if (isinstance)(elem, Object)]  #325 (line in Coconut source)
            nothing_yet: T.Mapping[str, Value] = {}  #326 (line in Coconut source)
            return _merge(_coconut_case_fields_16, reduce((lambda xs, ys: {**ys, **xs}), others, nothing_yet), _coconut_case_repeated_1)  #327 (line in Coconut source)
        _coconut_case_item_20 = state  #328 (line in Coconut source)
        _coconut_case_item_21 = pair  #328 (line in Coconut source)
        if _coconut.bool():  #328 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, _coconut.abc.Sequence)  #328 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_20) == 3  #328 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #328 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 2  #328 (line in Coconut source)
            _coconut_case_fields_17 = _coconut_case_item_20[0]  # pyright: ignore[reportGeneralTypeIssues]  #328 (line in Coconut source)
            from_others = _coconut_case_item_20[1]  # pyright: ignore[reportGeneralTypeIssues]  #328 (line in Coconut source)
            _coconut_case_repeated_2 = _coconut_case_item_20[2]  # pyright: ignore[reportGeneralTypeIssues]  #328 (line in Coconut source)
            key = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #328 (line in Coconut source)
            value = _coconut_case_item_21[1]  # pyright: ignore[reportGeneralTypeIssues]  #328 (line in Coconut source)
            twice = [key,] if key in _coconut_case_fields_17 and key not in from_others else []  #329 (line in Coconut source)
            return (_coconut_case_fields_17 | {key: value}, from_others - {key}, _coconut_case_repeated_2 + twice)  #330 (line in Coconut source)


        raise _coconut.NotImplementedError  #315 (line in Coconut source)
else:  #315 (line in Coconut source)
    @_coconut_tco  #315 (line in Coconut source)
    @_coconut_match_params('2 state, pair', {"state": '(_coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]])', "pair": '(_coconut.typing.Tuple[str, Value])', "return": '(_coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]])'})  #319 (line in Coconut source)
    def _with_pair(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #315 (line in Coconut source)
        """
    Adds a field, where <<: *other adds the ones of another mapping that
    aren't here already, and that can be replaced later.
    """  #315 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #315 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #315 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #315 (line in Coconut source)
        if not _coconut_match_check_3:  #323 (line in Coconut source)
            if _coconut_match_args_len == 2:  #323 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #323 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1]  #323 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list) or _coconut.isinstance(_coconut_match_temp_60, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_60) == 3) and ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 2) and (_coconut_match_temp_61[0] == "<<"):  #323 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_60[0]  #323 (line in Coconut source)
                    _coconut_match_set_name_repeated = _coconut_match_temp_60[2]  #323 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_temp_61[1]  #323 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Object):  #323 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, Object, 'Object', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #323 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_63[0]  #323 (line in Coconut source)
                            if not _coconut_match_kwargs:  #323 (line in Coconut source)
                                _coconut_match_check_3 = True  #323 (line in Coconut source)
            if _coconut_match_check_3:  #323 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #323 (line in Coconut source)
                repeated = _coconut_match_set_name_repeated  #323 (line in Coconut source)
                items = _coconut_match_set_name_items  #323 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_60, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #323 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_pair:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #323 (line in Coconut source)

                return _coconut_tail_call_of(_merge)(fields, items, repeated)  #323 (line in Coconut source)

        if not _coconut_match_check_3:  #324 (line in Coconut source)
            if not TYPE_CHECKING:  #324 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 2 else -1  #324 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) else -1) if _coconut_case_fact_0 == 3 else -1  #324 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #324 (line in Coconut source)
                if _coconut_match_args_len == 2:  #324 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #324 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[1]  #324 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) == 3) and ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 2) and (_coconut_match_temp_65[0] == "<<"):  #324 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_64[0]  #324 (line in Coconut source)
                        _coconut_match_set_name_repeated = _coconut_match_temp_64[2]  #324 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_temp_65[1]  #324 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_66, Array):  #324 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Array, 'Array', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                            if _coconut_match_temp_67 is not None:  #324 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_67[0]  #324 (line in Coconut source)
                                if not _coconut_match_kwargs:  #324 (line in Coconut source)
                                    _coconut_match_check_3 = True  #324 (line in Coconut source)
                if _coconut_match_check_3:  #324 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #324 (line in Coconut source)
                    repeated = _coconut_match_set_name_repeated  #324 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #324 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #324 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_pair:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #324 (line in Coconut source)

                    others = [elem.items for elem in elems if (isinstance)(elem, Object)]  #325 (line in Coconut source)
                    nothing_yet: T.Mapping[str, Value] = {}  #326 (line in Coconut source)
                    return _coconut_tail_call_of(_merge)(fields, reduce((lambda xs, ys: {**ys, **xs}), others, nothing_yet), repeated)  #327 (line in Coconut source)

        if not _coconut_match_check_3:  #328 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #328 (line in Coconut source)
                if _coconut_match_args_len == 2:  #328 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #328 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1]  #328 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_68) == 3) and ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_69) == 2):  #328 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_68[0]  #328 (line in Coconut source)
                        _coconut_match_set_name_from_others = _coconut_match_temp_68[1]  #328 (line in Coconut source)
                        _coconut_match_set_name_repeated = _coconut_match_temp_68[2]  #328 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_69[0]  #328 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_69[1]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_3 = True  #328 (line in Coconut source)
                if _coconut_match_check_3:  #328 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #328 (line in Coconut source)
                    from_others = _coconut_match_set_name_from_others  #328 (line in Coconut source)
                    repeated = _coconut_match_set_name_repeated  #328 (line in Coconut source)
                    key = _coconut_match_set_name_key  #328 (line in Coconut source)
                    value = _coconut_match_set_name_value  #328 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #328 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_pair:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)

                    twice = [key,] if key in fields and key not in from_others else []  #329 (line in Coconut source)
                    return (fields | {key: value}, from_others - {key}, repeated + twice)  #330 (line in Coconut source)



        if _coconut_match_check_3 is False:  #315 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_pair:', _coconut_match_args, _coconut_match_kwargs)  #315 (line in Coconut source)




def _merge(  #333 (line in Coconut source)
    fields: frozendict[str, Value], others: T.Mapping[str, Value], repeated: T.List[str]  #334 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[frozendict[str, Value], frozenset[str], T.List[str]]):  #335 (line in Coconut source)
    new = {key: value for key, value in others.items() if key not in fields}  #336 (line in Coconut source)
    return (fields | new, frozenset(new), repeated)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #333 (line in Coconut source)


_NULLS = frozenset(["null", "Null", "NULL", "~", ""])  #340 (line in Coconut source)
_TRUE = frozenset((cased for word in ["y", "yes", "on", "true"] for cased in (word, word.upper(), word.title())))  #341 (line in Coconut source)
_FALSE = frozenset((cased for word in ["n", "no", "off", "false"] for cased in (word, word.upper(), word.title())))  #342 (line in Coconut source)
_decimal = _re.compile(r"([+-]?[0-9]+)(\.[0-9]*)?([eE][+-]?[0-9]+)?")  #343 (line in Coconut source)
_whole = _re.compile(r"0x[0-9A-Fa-f]+|0o[0-7]+")  #344 (line in Coconut source)


if TYPE_CHECKING:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    def textToValue(style: Style, tag: Tag, text: str) -> Value:  #347 (line in Coconut source)
        """
    textToValue :: Style -> Tag -> Text -> Value
    -- what a scalar means: 1 is a Number, and yes is a Bool, unless it's in
    --  quotes or tagged as !!str
    """  #347 (line in Coconut source)

        if _coconut.bool():  #354 (line in Coconut source)
            _coconut_case_style_2 = _coconut_sentinel  #354 (line in Coconut source)
            return String(text)  #354 (line in Coconut source)
        if _coconut.bool():  #355 (line in Coconut source)
            return String(text)  #355 (line in Coconut source)
        if text in _NULLS:  #356 (line in Coconut source)
            return Null()  #356 (line in Coconut source)
        if text in _TRUE:  #357 (line in Coconut source)
            return Bool(True)  #357 (line in Coconut source)
        if text in _FALSE:  #358 (line in Coconut source)
            return Bool(False)  #358 (line in Coconut source)
        _coconut_case_match_to_1 = textToScientific(text)  #359 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #361 (line in Coconut source)
        if TYPE_CHECKING:  #361 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #361 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #361 (line in Coconut source)
            n = _coconut_sentinel  #361 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #361 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #361 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_70[0]  #361 (line in Coconut source)
                _coconut_case_match_check_1 = True  #361 (line in Coconut source)
        if _coconut_case_match_check_1:  #361 (line in Coconut source)
            n = _coconut_match_set_name_n  #361 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #361 (line in Coconut source)
            return Number(n)  #361 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #362 (line in Coconut source)
            if TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #362 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #362 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #362 (line in Coconut source)
                if _coconut_match_temp_71 is not None:  #362 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #362 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #362 (line in Coconut source)
                return String(text)  #362 (line in Coconut source)


        if _coconut_case_match_check_1 is False:  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #360 (line in Coconut source)
                    _coconut.match_already_handled()  #360 (line in Coconut source)
                else:  #360 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #360 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #360 (line in Coconut source)

        raise _coconut_MatchError('match textToScientific(text):', _coconut_case_match_to_1)  #360 (line in Coconut source)

else:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    @_coconut_match_params('2 style, tag, text', {"style": 'Style', "tag": 'Tag', "text": 'str', "return": 'Value'})  #352 (line in Coconut source)
    def textToValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #347 (line in Coconut source)
        """
    textToValue :: Style -> Tag -> Text -> Value
    -- what a scalar means: 1 is a Number, and yes is a Bool, unless it's in
    --  quotes or tagged as !!str
    """  #347 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #347 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #347 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #347 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #347 (line in Coconut source)
        if not _coconut_match_check_4:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("style" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (SingleQuoted, DoubleQuoted, Folded)):  #354 (line in Coconut source)
                    _coconut_match_set_name_style = _coconut_match_args[0]  #354 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #354 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_72  #354 (line in Coconut source)
                    if not _coconut_match_kwargs:  #354 (line in Coconut source)
                        _coconut_match_check_4 = True  #354 (line in Coconut source)
            if _coconut_match_check_4:  #354 (line in Coconut source)
                style = _coconut_match_set_name_style  #354 (line in Coconut source)
                text = _coconut_match_set_name_text  #354 (line in Coconut source)

                return _coconut_tail_call_of(String)(text)  #354 (line in Coconut source)

        if not _coconut_match_check_4:  #355 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #355 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #355 (line in Coconut source)
                if _coconut_match_args[1] == StrTag():  #355 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #355 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_73  #355 (line in Coconut source)
                    if not _coconut_match_kwargs:  #355 (line in Coconut source)
                        _coconut_match_check_4 = True  #355 (line in Coconut source)
            if _coconut_match_check_4:  #355 (line in Coconut source)
                text = _coconut_match_set_name_text  #355 (line in Coconut source)

                return _coconut_tail_call_of(String)(text)  #355 (line in Coconut source)

        if not _coconut_match_check_4:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #356 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #356 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_74  #356 (line in Coconut source)
                if not _coconut_match_kwargs:  #356 (line in Coconut source)
                    _coconut_match_check_4 = True  #356 (line in Coconut source)
            if _coconut_match_check_4:  #356 (line in Coconut source)
                text = _coconut_match_set_name_text  #356 (line in Coconut source)
                if text in _NULLS:  #356 (line in Coconut source)

                    return _coconut_tail_call_of(Null)()  #356 (line in Coconut source)
                else:  #356 (line in Coconut source)
                    _coconut_match_check_4 = False  #356 (line in Coconut source)

        if not _coconut_match_check_4:  #357 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #357 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #357 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #357 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_75  #357 (line in Coconut source)
                if not _coconut_match_kwargs:  #357 (line in Coconut source)
                    _coconut_match_check_4 = True  #357 (line in Coconut source)
            if _coconut_match_check_4:  #357 (line in Coconut source)
                text = _coconut_match_set_name_text  #357 (line in Coconut source)
                if text in _TRUE:  #357 (line in Coconut source)

                    return _coconut_tail_call_of(Bool)(True)  #357 (line in Coconut source)
                else:  #357 (line in Coconut source)
                    _coconut_match_check_4 = False  #357 (line in Coconut source)

        if not _coconut_match_check_4:  #358 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #358 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #358 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #358 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_76  #358 (line in Coconut source)
                if not _coconut_match_kwargs:  #358 (line in Coconut source)
                    _coconut_match_check_4 = True  #358 (line in Coconut source)
            if _coconut_match_check_4:  #358 (line in Coconut source)
                text = _coconut_match_set_name_text  #358 (line in Coconut source)
                if text in _FALSE:  #358 (line in Coconut source)

                    return _coconut_tail_call_of(Bool)(False)  #358 (line in Coconut source)
                else:  #358 (line in Coconut source)
                    _coconut_match_check_4 = False  #358 (line in Coconut source)

        if not _coconut_match_check_4:  #359 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #359 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #359 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_77  #359 (line in Coconut source)
                if not _coconut_match_kwargs:  #359 (line in Coconut source)
                    _coconut_match_check_4 = True  #359 (line in Coconut source)
            if _coconut_match_check_4:  #359 (line in Coconut source)
                text = _coconut_match_set_name_text  #359 (line in Coconut source)

                _coconut_case_match_to_1 = textToScientific(text)  #360 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #361 (line in Coconut source)
                if TYPE_CHECKING:  #361 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #361 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #361 (line in Coconut source)
                    n = _coconut_sentinel  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Just):  #361 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                    if _coconut_match_temp_70 is not None:  #361 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_70[0]  #361 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #361 (line in Coconut source)
                if _coconut_case_match_check_1:  #361 (line in Coconut source)
                    n = _coconut_match_set_name_n  #361 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #361 (line in Coconut source)
                    return _coconut_tail_call_of(Number)(n)  #361 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #362 (line in Coconut source)
                    if TYPE_CHECKING:  #362 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #362 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #362 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #362 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #362 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #362 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #362 (line in Coconut source)
                        return _coconut_tail_call_of(String)(text)  #362 (line in Coconut source)


                if _coconut_case_match_check_1 is False:  #360 (line in Coconut source)
                    if TYPE_CHECKING:  #360 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #360 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #360 (line in Coconut source)
                            _coconut.match_already_handled()  #360 (line in Coconut source)
                        else:  #360 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_1)  #360 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_1)  #360 (line in Coconut source)

                raise _coconut_MatchError('match textToScientific(text):', _coconut_case_match_to_1)  #360 (line in Coconut source)


        if _coconut_match_check_4 is False:  #347 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def textToValue:', _coconut_match_args, _coconut_match_kwargs)  #347 (line in Coconut source)




@_coconut_tco  #365 (line in Coconut source)
def textToScientific(text: str) -> Maybe[T.Any]:  #365 (line in Coconut source)
    """
    textToScientific :: Text -> Either String Scientific
    -- the number that a scalar is, if it's one, as an int or a float if
    --  that has all of its digits
    """  #370 (line in Coconut source)
    if _whole.fullmatch(text):  #371 (line in Coconut source)
        return _coconut_tail_call_of(Just)(int(text, 0))  #371 (line in Coconut source)
    return _coconut_tail_call_of(_decimal_number)(_decimal.fullmatch(text))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textToScientific)  #365 (line in Coconut source)


if TYPE_CHECKING:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def _decimal_number(m: T.Any) -> Maybe[T.Any]:  #374 (line in Coconut source)

        if m is None:  #376 (line in Coconut source)
            return nothing  #376 (line in Coconut source)
        _coconut_case_m_0 = m  #377 (line in Coconut source)
        if _coconut_case_m_0.group(2) is None and _coconut_case_m_0.group(3) is None:  #377 (line in Coconut source)
            return Just(int(_coconut_case_m_0.group(1)))  #377 (line in Coconut source)
        return Just(_float_or_exact(m.group(1) + (m.group(2) or "").rstrip(".") + (m.group(3) or "")))  #378 (line in Coconut source)


else:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'Maybe[T.Any]'})  #375 (line in Coconut source)
    def _decimal_number(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #374 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #374 (line in Coconut source)
        if not _coconut_match_check_5:  #376 (line in Coconut source)
            if _coconut_match_args_len == 1:  #376 (line in Coconut source)
                if _coconut_match_args[0] is None:  #376 (line in Coconut source)
                    if not _coconut_match_kwargs:  #376 (line in Coconut source)
                        _coconut_match_check_5 = True  #376 (line in Coconut source)
            if _coconut_match_check_5:  #376 (line in Coconut source)

                return nothing  #376 (line in Coconut source)

        if not _coconut_match_check_5:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #377 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #377 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #377 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_78  #377 (line in Coconut source)
                if not _coconut_match_kwargs:  #377 (line in Coconut source)
                    _coconut_match_check_5 = True  #377 (line in Coconut source)
            if _coconut_match_check_5:  #377 (line in Coconut source)
                m = _coconut_match_set_name_m  #377 (line in Coconut source)
                if m.group(2) is None and m.group(3) is None:  #377 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(int(m.group(1)))  #377 (line in Coconut source)
                else:  #377 (line in Coconut source)
                    _coconut_match_check_5 = False  #377 (line in Coconut source)

        if not _coconut_match_check_5:  #378 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #378 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #378 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #378 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_79  #378 (line in Coconut source)
                if not _coconut_match_kwargs:  #378 (line in Coconut source)
                    _coconut_match_check_5 = True  #378 (line in Coconut source)
            if _coconut_match_check_5:  #378 (line in Coconut source)
                m = _coconut_match_set_name_m  #378 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_float_or_exact(m.group(1) + (m.group(2) or "").rstrip(".") + (m.group(3) or "")))  #378 (line in Coconut source)



        if _coconut_match_check_5 is False:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decimal_number:', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)




def _values(events: _coconut.typing.Iterable[Event]) -> (_coconut.typing.Tuple[T.List[Warning], T.List[Value]]):  #381 (line in Coconut source)
    """The value of each document, and what's odd about them."""  #382 (line in Coconut source)
    start = _Decoding(None, None, frozendict(), ())  #383 (line in Coconut source)
    end = reduce(_decode_event, events, start)  #384 (line in Coconut source)
    if end.frames is not None:  #385 (line in Coconut source)
        raise UnexpectedEvent(nothing, nothing)  #386 (line in Coconut source)
    return list(end.warnings), _in_order(end.documents)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #381 (line in Coconut source)


def _one_value(events: _coconut.typing.Iterable[Event]) -> (_coconut.typing.Tuple[T.List[Warning], Value]):  #390 (line in Coconut source)
    """A document that's empty is null."""  #391 (line in Coconut source)
    warnings, documents = _values(events)  #392 (line in Coconut source)
    _coconut_case_match_to_2 = documents  #393 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #394 (line in Coconut source)
    if TYPE_CHECKING:  #394 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #394 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 0):  #394 (line in Coconut source)
        _coconut_case_match_check_2 = True  #394 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #394 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #394 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #394 (line in Coconut source)
        return warnings, Null()  #395 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #396 (line in Coconut source)
        if TYPE_CHECKING:  #396 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #396 (line in Coconut source)
            _coconut_match_set_name_document = _coconut_sentinel  #396 (line in Coconut source)
            document = _coconut_sentinel  #396 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 1):  #396 (line in Coconut source)
            _coconut_match_set_name_document = _coconut_case_match_to_2[0]  #396 (line in Coconut source)
            _coconut_case_match_check_2 = True  #396 (line in Coconut source)
        if _coconut_case_match_check_2:  #396 (line in Coconut source)
            document = _coconut_match_set_name_document  #396 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #396 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [document]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #396 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #396 (line in Coconut source)
            return warnings, document  #397 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #398 (line in Coconut source)
        raise MultipleDocuments()  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_value)  #390 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #402 (line in Coconut source)
if TYPE_CHECKING:  #402 (line in Coconut source)
    _Result = _coconut.TypeAliasType("_Result", 'Either[ParseException, (_coconut.typing.Tuple[T.List[Warning], _coconut_typevar_A_2])]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #402 (line in Coconut source)
else:  #402 (line in Coconut source)
    _Result = _coconut_type_alias('_Result', 'Either[ParseException, (_coconut.typing.Tuple[T.List[Warning], _coconut_typevar_A_2])]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #402 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #405 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def _attempt(decode: _coconut.typing.Callable[[], (_coconut.typing.Tuple[T.List[Warning], _coconut_typevar_A_3])]) -> _Result[_coconut_typevar_A_3]:  #405 (line in Coconut source)
    try:  #406 (line in Coconut source)
        return Right(decode())  #407 (line in Coconut source)
    except ParseException as err:  #408 (line in Coconut source)
        return _coconut_tail_call_of(Left)(err)  #409 (line in Coconut source)
    except YamlException as problem:  #410 (line in Coconut source)
        return _coconut_tail_call_of(Left)(InvalidYaml(Just(problem)))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #405 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def _parsed(tp: T.Any, value: Value) -> Either:  #414 (line in Coconut source)
    return _coconut_tail_call_of(_with_path_prefix)(parseJSON(tp, value))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #414 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def _parsed_all(tp: T.Any, values: T.List[Value]) -> Either[str, T.List[T.Any]]:  #417 (line in Coconut source)
    results = [_parsed(tp, value) for value in values]  #418 (line in Coconut source)
    failures = [result for result in results if (isinstance)(result, Left)]  #419 (line in Coconut source)
    if failures:  #420 (line in Coconut source)
        return failures[0]  #420 (line in Coconut source)
    return _coconut_tail_call_of(Right)([result.x for result in results])  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed_all)  #417 (line in Coconut source)


def _decode_one(tp: T.Any, events: _coconut.typing.Iterable[Event]) -> _Result[Either]:  #423 (line in Coconut source)
    if TYPE_CHECKING:  #424 (line in Coconut source)
        _coconut_lambda_0 = (lambda found: ((found[0], _parsed(tp, found[1]))))  #424 (line in Coconut source)
    else:  #424 (line in Coconut source)
        def _coconut_lambda_0(found):  #424 (line in Coconut source)
            return (found[0], _parsed(tp, found[1]))  #424 (line in Coconut source)

    return (fmap)(((lambda found: ((found[0], _parsed(tp, found[1])))) if TYPE_CHECKING else _coconut_lambda_0), _attempt(lambda: _one_value(events)))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_one)  #423 (line in Coconut source)


def _decode_all(tp: T.Any, events: _coconut.typing.Iterable[Event]) -> _Result[Either]:  #427 (line in Coconut source)
    if TYPE_CHECKING:  #428 (line in Coconut source)
        _coconut_lambda_1 = (lambda found: ((found[0], _parsed_all(tp, found[1]))))  #428 (line in Coconut source)
    else:  #428 (line in Coconut source)
        def _coconut_lambda_1(found):  #428 (line in Coconut source)
            return (found[0], _parsed_all(tp, found[1]))  #428 (line in Coconut source)

    return (fmap)(((lambda found: ((found[0], _parsed_all(tp, found[1])))) if TYPE_CHECKING else _coconut_lambda_1), _attempt(lambda: _values(events)))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_all)  #427 (line in Coconut source)


if TYPE_CHECKING:  #431 (line in Coconut source)
    @_coconut_tco  #431 (line in Coconut source)
    def _flattened(result: _Result[Either]) -> _Result[T.Any]:  #431 (line in Coconut source)
        """A value of the wrong type as an error like any other."""  #431 (line in Coconut source)

        _coconut_case_fields_18 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #434 (line in Coconut source)
            _coconut_case_item_22 = _coconut.fields_of(Right)(result)[0]  #434 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_22, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_22, (_coconut.str, _coconut.bytes))  #434 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_22) == 2  #434 (line in Coconut source)
            _coconut_case_item_23 = _coconut_case_item_22[1]  # pyright: ignore[reportGeneralTypeIssues]  #434 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, Left)  #434 (line in Coconut source)
            message = _coconut.fields_of(Left)(_coconut_case_item_23)[0]  #434 (line in Coconut source)
            return Left(AesonException(message))  #434 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #435 (line in Coconut source)
            _coconut_case_item_24 = _coconut.fields_of(Right)(result)[0]  #435 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_24, (_coconut.str, _coconut.bytes))  #435 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_24) == 2  #435 (line in Coconut source)
            _coconut_case_item_25 = _coconut_case_item_24[1]  # pyright: ignore[reportGeneralTypeIssues]  #435 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_25, Right)  #435 (line in Coconut source)
            warnings = _coconut_case_item_24[0]  # pyright: ignore[reportGeneralTypeIssues]  #435 (line in Coconut source)
            x = _coconut.fields_of(Right)(_coconut_case_item_25)[0]  #435 (line in Coconut source)
            return Right((warnings, x))  #435 (line in Coconut source)
        failed = _coconut_sentinel  #436 (line in Coconut source)
        return failed  #436 (line in Coconut source)


else:  #431 (line in Coconut source)
    @_coconut_tco  #431 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '_Result[Either]', "return": '_Result[T.Any]'})  #432 (line in Coconut source)
    def _flattened(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #431 (line in Coconut source)
        """A value of the wrong type as an error like any other."""  #431 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #431 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #431 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #431 (line in Coconut source)
        if not _coconut_match_check_6:  #434 (line in Coconut source)
            if _coconut_match_args_len == 1:  #434 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0]  #434 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, Right):  #434 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, Right, 'Right', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #434 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_temp_81[0]  #434 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list) or _coconut.isinstance(_coconut_match_temp_82, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_82) == 2):  #434 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut_match_temp_82[1]  #434 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_83, Left):  #434 (line in Coconut source)
                                _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Left, 'Left', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
                                if _coconut_match_temp_84 is not None:  #434 (line in Coconut source)
                                    _coconut_match_set_name_message = _coconut_match_temp_84[0]  #434 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #434 (line in Coconut source)
                                        _coconut_match_check_6 = True  #434 (line in Coconut source)
            if _coconut_match_check_6:  #434 (line in Coconut source)
                message = _coconut_match_set_name_message  #434 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_82, _coconut.str_like_types)):  #434 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _flattened:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #434 (line in Coconut source)

                return _coconut_tail_call_of(Left)(AesonException(message))  #434 (line in Coconut source)

        if not _coconut_match_check_6:  #435 (line in Coconut source)
            if _coconut_match_args_len == 1:  #435 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0]  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, Right):  #435 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_85, Right, 'Right', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #435 (line in Coconut source)
                        _coconut_match_temp_87 = _coconut_match_temp_86[0]  #435 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_87, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_87, _coconut.list) or _coconut.isinstance(_coconut_match_temp_87, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_87) == 2):  #435 (line in Coconut source)
                            _coconut_match_set_name_warnings = _coconut_match_temp_87[0]  #435 (line in Coconut source)
                            _coconut_match_temp_88 = _coconut_match_temp_87[1]  #435 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_88, Right):  #435 (line in Coconut source)
                                _coconut_match_temp_89 = _coconut_match_fields(_coconut_match_temp_88, Right, 'Right', 1)  # type: _coconut_matched_fields  #435 (line in Coconut source)
                                if _coconut_match_temp_89 is not None:  #435 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_89[0]  #435 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #435 (line in Coconut source)
                                        _coconut_match_check_6 = True  #435 (line in Coconut source)
            if _coconut_match_check_6:  #435 (line in Coconut source)
                warnings = _coconut_match_set_name_warnings  #435 (line in Coconut source)
                x = _coconut_match_set_name_x  #435 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_87, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_87, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_87, _coconut.str_like_types)):  #435 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _flattened:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #435 (line in Coconut source)

                return _coconut_tail_call_of(Right)((warnings, x))  #435 (line in Coconut source)

        if not _coconut_match_check_6:  #436 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("failed" in _coconut_match_kwargs)):  #436 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("failed")  #436 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_match_temp_90  #436 (line in Coconut source)
                if not _coconut_match_kwargs:  #436 (line in Coconut source)
                    _coconut_match_check_6 = True  #436 (line in Coconut source)
            if _coconut_match_check_6:  #436 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #436 (line in Coconut source)

                return failed  #436 (line in Coconut source)



        if _coconut_match_check_6 is False:  #431 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flattened:', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)




@_coconut_tco  #439 (line in Coconut source)
def _from_source(decode: _coconut.typing.Callable[[_coconut.typing.Iterable[Event]], _Result[T.Any]], source: ConduitT) -> IO[_Result[T.Any]]:  #439 (line in Coconut source)
    """Decodes what a conduit gives."""  #440 (line in Coconut source)
    run = runConduitRes((_coconut_op_U2e_U7c)(source, sinkList))  #441 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _collected(decode, run))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_source)  #439 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def _collected(decode: _coconut.typing.Callable[[_coconut.typing.Iterable[Event]], _Result[T.Any]], run: IO[T.List[Event]]) -> _Result[T.Any]:  #445 (line in Coconut source)
    _coconut_case_match_to_3 = _attempt(lambda: ([], unIO(run)))  #446 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #447 (line in Coconut source)
    if TYPE_CHECKING:  #447 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #447 (line in Coconut source)
        _coconut_match_set_name_events = _coconut_sentinel  #447 (line in Coconut source)
        events = _coconut_sentinel  #447 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right):  #447 (line in Coconut source)
        _coconut_match_temp_91 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #447 (line in Coconut source)
        if _coconut_match_temp_91 is not None:  #447 (line in Coconut source)
            _coconut_match_temp_92 = _coconut_match_temp_91[0]  #447 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list) or _coconut.isinstance(_coconut_match_temp_92, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_92) == 2):  #447 (line in Coconut source)
                _coconut_match_set_name_events = _coconut_match_temp_92[1]  #447 (line in Coconut source)
                _coconut_case_match_check_3 = True  #447 (line in Coconut source)
    if _coconut_case_match_check_3:  #447 (line in Coconut source)
        events = _coconut_match_set_name_events  #447 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_92, _coconut.str_like_types)):  #447 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, events)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #447 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #447 (line in Coconut source)
        return _coconut_tail_call_of(decode)(events)  #448 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #449 (line in Coconut source)
        if TYPE_CHECKING:  #449 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #449 (line in Coconut source)
        failed = _coconut_case_match_to_3  #449 (line in Coconut source)
        return failed  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #445 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def decodeHelper(tp: T.Any, source: ConduitT) -> IO[_Result[Either]]:  #453 (line in Coconut source)
    """
    decodeHelper :: FromJSON a => ConduitM () Event Parse () -> IO (Either ParseException ([Warning], Either String a))
    -- decodes the events that a conduit gives, for the functions of Text.Libyaml
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of(_from_source)(_coconut_partial(_decode_one, tp), source)  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHelper)  #453 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def decodeAllHelper(tp: T.Any, source: ConduitT) -> IO[_Result[Either]]:  #461 (line in Coconut source)
    """
    decodeAllHelper :: FromJSON a => ConduitM () Event Parse () -> IO (Either ParseException ([Warning], Either String [a]))
    """  #464 (line in Coconut source)
    return _coconut_tail_call_of(_from_source)(_coconut_partial(_decode_all, tp), source)  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAllHelper)  #461 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def decodeHelper_(tp: T.Any, source: ConduitT) -> IO[_Result[T.Any]]:  #468 (line in Coconut source)
    """
    decodeHelper_ :: FromJSON a => ConduitM () Event Parse () -> IO (Either ParseException ([Warning], a))
    -- where every exception, except asynchronous ones, is a ParseException
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(_catching)(_from_source(_coconut_base_compose(_coconut_partial(_decode_one, tp), (_flattened, 0, False)), source))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeHelper_)  #468 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def decodeAllHelper_(tp: T.Any, source: ConduitT) -> IO[_Result[T.Any]]:  #476 (line in Coconut source)
    """
    decodeAllHelper_ :: FromJSON a => ConduitM () Event Parse () -> IO (Either ParseException ([Warning], [a]))
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(_catching)(_from_source(_coconut_base_compose(_coconut_partial(_decode_all, tp), (_flattened, 0, False)), source))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAllHelper_)  #476 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def _catching(decoded: IO[_Result[T.Any]]) -> IO[_Result[T.Any]]:  #483 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _caught(decoded))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catching)  #483 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def _caught(decoded: IO[_Result[T.Any]]) -> _Result[T.Any]:  #486 (line in Coconut source)
    try:  #487 (line in Coconut source)
        return unIO(decoded)  #488 (line in Coconut source)
    except SomeAsyncException:  #489 (line in Coconut source)
        raise  #490 (line in Coconut source)
    except Exception as err:  #491 (line in Coconut source)
        return _coconut_tail_call_of(Left)(OtherParseException(err))  #492 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caught)  #486 (line in Coconut source)


if TYPE_CHECKING:  #498 (line in Coconut source)
    StringStyle = _coconut.TypeAliasType("StringStyle", '_coconut.typing.Callable[[str], (_coconut.typing.Tuple[Tag, Style])]')  # type: _coconut.typing.TypeAlias  #498 (line in Coconut source)
else:  #498 (line in Coconut source)
    StringStyle = _coconut_type_alias('StringStyle', '_coconut.typing.Callable[[str], (_coconut.typing.Tuple[Tag, Style])]', _coconut.globals())  #498 (line in Coconut source)



#: specialStrings :: HashSet Text
#: -- strings that would be something else without quotes
specialStrings: frozenset[str] = frozenset(  #503 (line in Coconut source)
    "y Y yes Yes YES n N no No NO true True TRUE false False FALSE on On ON off Off OFF null Null NULL ~ *".split())  #504 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #503 (line in Coconut source)
    _coconut.globals())  #504 (line in Coconut source)


def isNumeric(text: str) -> bool:  #508 (line in Coconut source)
    return (isinstance)(textToScientific(text), Just)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNumeric)  #508 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def isSpecialString(text: str) -> bool:  #511 (line in Coconut source)
    """
    isSpecialString :: Text -> Bool
    -- whether a string needs quotes, since it would be a Bool, a Number, or Null without them
    """  #515 (line in Coconut source)
    if text in specialStrings:  #516 (line in Coconut source)
        return True  #516 (line in Coconut source)
    return _coconut_tail_call_of(isNumeric)(text)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSpecialString)  #511 (line in Coconut source)


if TYPE_CHECKING:  #519 (line in Coconut source)
    def defaultStringStyle(text: str) -> (_coconut.typing.Tuple[Tag, Style]):  #519 (line in Coconut source)
        """
    defaultStringStyle :: StringStyle
    -- a block for strings with line breaks, quotes for special ones, and nothing otherwise
    """  #519 (line in Coconut source)

        if "\n" in text:  #525 (line in Coconut source)
            return (NoTag(), Literal())  #525 (line in Coconut source)
        if isSpecialString(text):  #526 (line in Coconut source)
            return (NoTag(), SingleQuoted())  #526 (line in Coconut source)
        return (NoTag(), PlainNoTag())  #527 (line in Coconut source)


else:  #519 (line in Coconut source)
    @_coconut_match_params('0 text', {"text": 'str', "return": '(_coconut.typing.Tuple[Tag, Style])'})  #519 (line in Coconut source)
    def defaultStringStyle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #519 (line in Coconut source)
        """
    defaultStringStyle :: StringStyle
    -- a block for strings with line breaks, quotes for special ones, and nothing otherwise
    """  #519 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #519 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #519 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #519 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #519 (line in Coconut source)
        if not _coconut_match_check_7:  #525 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #525 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #525 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #525 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_93  #525 (line in Coconut source)
                if not _coconut_match_kwargs:  #525 (line in Coconut source)
                    _coconut_match_check_7 = True  #525 (line in Coconut source)
            if _coconut_match_check_7:  #525 (line in Coconut source)
                text = _coconut_match_set_name_text  #525 (line in Coconut source)
                if "\n" in text:  #525 (line in Coconut source)

                    return (NoTag(), Literal())  #525 (line in Coconut source)
                else:  #525 (line in Coconut source)
                    _coconut_match_check_7 = False  #525 (line in Coconut source)

        if not _coconut_match_check_7:  #526 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #526 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("text" in _coconut_match_kwargs)):  #526 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("text")  #526 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_94  #526 (line in Coconut source)
                if not _coconut_match_kwargs:  #526 (line in Coconut source)
                    _coconut_match_check_7 = True  #526 (line in Coconut source)
            if _coconut_match_check_7:  #526 (line in Coconut source)
                text = _coconut_match_set_name_text  #526 (line in Coconut source)
                if isSpecialString(text):  #526 (line in Coconut source)

                    return (NoTag(), SingleQuoted())  #526 (line in Coconut source)
                else:  #526 (line in Coconut source)
                    _coconut_match_check_7 = False  #526 (line in Coconut source)

        if not _coconut_match_check_7:  #527 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #527 (line in Coconut source)
            if _coconut_match_args_len == 1:  #527 (line in Coconut source)
                if not _coconut_match_kwargs:  #527 (line in Coconut source)
                    _coconut_match_check_7 = True  #527 (line in Coconut source)
            if _coconut_match_check_7:  #527 (line in Coconut source)

                return (NoTag(), PlainNoTag())  #527 (line in Coconut source)



        if _coconut_match_check_7 is False:  #519 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def defaultStringStyle:', _coconut_match_args, _coconut_match_kwargs)  #519 (line in Coconut source)




if TYPE_CHECKING:  #530 (line in Coconut source)
    @_coconut_tco  #530 (line in Coconut source)
    def stringScalar(style: StringStyle, anchor: Anchor, text: str) -> Event:  #530 (line in Coconut source)
        """
    stringScalar :: StringStyle -> Maybe Text -> Text -> Event
    """  #530 (line in Coconut source)

        if text == "":  #535 (line in Coconut source)
            return EventScalar("", NoTag(), SingleQuoted(), anchor)  #535 (line in Coconut source)
        tag, how = style(text)  #537 (line in Coconut source)
        return EventScalar(text, tag, how, anchor)  #538 (line in Coconut source)


else:  #530 (line in Coconut source)
    @_coconut_tco  #530 (line in Coconut source)
    @_coconut_match_params('0 style, anchor, text', {"style": 'StringStyle', "anchor": 'Anchor', "text": 'str', "return": 'Event'})  #533 (line in Coconut source)
    def stringScalar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #530 (line in Coconut source)
        """
    stringScalar :: StringStyle -> Maybe Text -> Text -> Event
    """  #530 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #530 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #530 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #530 (line in Coconut source)
        if not _coconut_match_check_8:  #535 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("anchor" not in _coconut_match_kwargs):  #535 (line in Coconut source)
                if _coconut_match_args[2] == "":  #535 (line in Coconut source)
                    _coconut_match_set_name_anchor = _coconut_match_args[1]  #535 (line in Coconut source)
                    if not _coconut_match_kwargs:  #535 (line in Coconut source)
                        _coconut_match_check_8 = True  #535 (line in Coconut source)
            if _coconut_match_check_8:  #535 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #535 (line in Coconut source)

                return _coconut_tail_call_of(EventScalar)("", NoTag(), SingleQuoted(), anchor)  #535 (line in Coconut source)

        if not _coconut_match_check_8:  #536 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("style" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("anchor" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #536 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("style")  #536 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("anchor")  #536 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #536 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_95  #536 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_96  #536 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_97  #536 (line in Coconut source)
                if not _coconut_match_kwargs:  #536 (line in Coconut source)
                    _coconut_match_check_8 = True  #536 (line in Coconut source)
            if _coconut_match_check_8:  #536 (line in Coconut source)
                style = _coconut_match_set_name_style  #536 (line in Coconut source)
                anchor = _coconut_match_set_name_anchor  #536 (line in Coconut source)
                text = _coconut_match_set_name_text  #536 (line in Coconut source)

                tag, how = style(text)  #537 (line in Coconut source)
                return _coconut_tail_call_of(EventScalar)(text, tag, how, anchor)  #538 (line in Coconut source)



        if _coconut_match_check_8 is False:  #530 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def stringScalar:', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)




def objToStream(style: StringStyle, x: T.Any) -> T.List[Event]:  #541 (line in Coconut source)
    """
    objToStream :: ToJSON a => StringStyle -> a -> [Event]
    -- a document with a value in it
    """  #545 (line in Coconut source)
    return [  #546 (line in Coconut source)
        EventStreamStart(),  #547 (line in Coconut source)
        EventDocumentStart(),  #548 (line in Coconut source)
        *objToEvents(style, x),  #549 (line in Coconut source)
        EventDocumentEnd(),  #550 (line in Coconut source)
        EventStreamEnd()]  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(objToStream)  #541 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def objToEvents(style: StringStyle, x: T.Any) -> _coconut.typing.Iterable[Event]:  #555 (line in Coconut source)
    """
    objToEvents :: ToJSON a => StringStyle -> a -> [Event] -> [Event]
    -- just the value's events (in Haskell, before the ones that it's given)
    """  #559 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(_next_event, style), (toJSON(x), None))  #560 (line in Coconut source)


# What's left to write is a linked list, of values and of the events that end collections.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(objToEvents)  #555 (line in Coconut source)


if TYPE_CHECKING:  #564 (line in Coconut source)
    _Todo = _coconut.TypeAliasType("_Todo", '_coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Union[Value, Event], T.Any])]')  # type: _coconut.typing.TypeAlias  #564 (line in Coconut source)
else:  #564 (line in Coconut source)
    _Todo = _coconut_type_alias('_Todo', '_coconut.typing.Optional[(_coconut.typing.Tuple[_coconut.typing.Union[Value, Event], T.Any])]', _coconut.globals())  #564 (line in Coconut source)



if TYPE_CHECKING:  #567 (line in Coconut source)
    def _next_event(style: StringStyle, todo: _Todo) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Event, _Todo])]:  #567 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #567 (line in Coconut source)
            if todo is None or _coconut.isinstance(todo, _coconut.tuple) and _coconut.len(todo) == 2:  #567 (line in Coconut source)
                pass  #567 (line in Coconut source)
            else:  #567 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(todo, todo if not _coconut.isinstance(todo, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #567 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #570 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #571 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #573 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #576 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #577 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #578 (line in Coconut source)
        if todo is None:  #569 (line in Coconut source)
            return None  #569 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #570 (line in Coconut source)
            _coconut_case_item_26 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #570 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_26, String)  #570 (line in Coconut source)
            text = _coconut.fields_of(String)(_coconut_case_item_26)[0]  #570 (line in Coconut source)
            _coconut_case_rest_7 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #570 (line in Coconut source)
            return (stringScalar(style, nothing, text), _coconut_case_rest_7)  #570 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #571 (line in Coconut source)
            _coconut_case_item_27 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #571 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, Array)  #571 (line in Coconut source)
            elems = _coconut.fields_of(Array)(_coconut_case_item_27)[0]  #571 (line in Coconut source)
            _coconut_case_rest_8 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #571 (line in Coconut source)
            return (EventSequenceStart(NoTag(), AnySequence(), nothing), _before(elems, (EventSequenceEnd(), _coconut_case_rest_8)))  #572 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #573 (line in Coconut source)
            _coconut_case_item_28 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #573 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, Object)  #573 (line in Coconut source)
            items = _coconut.fields_of(Object)(_coconut_case_item_28)[0]  #573 (line in Coconut source)
            _coconut_case_rest_9 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #573 (line in Coconut source)
            fields = [part for key, value in items.items() for part in (String(key), value)]  #574 (line in Coconut source)
            return (EventMappingStart(NoTag(), AnyMapping(), nothing), _before(fields, (EventMappingEnd(), _coconut_case_rest_9)))  #575 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #576 (line in Coconut source)
            _coconut_case_item_29 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #576 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_29, _coconut_case_instance_6)  #576 (line in Coconut source)
            _coconut_case_rest_10 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #576 (line in Coconut source)
            return (EventScalar("null", NullTag(), PlainNoTag(), nothing), _coconut_case_rest_10)  #576 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #577 (line in Coconut source)
            _coconut_case_item_30 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #577 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, Bool)  #577 (line in Coconut source)
            b = _coconut.fields_of(Bool)(_coconut_case_item_30)[0]  #577 (line in Coconut source)
            _coconut_case_rest_11 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #577 (line in Coconut source)
            return (EventScalar("true" if b else "false", BoolTag(), PlainNoTag(), nothing), _coconut_case_rest_11)  #577 (line in Coconut source)
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2 and _coconut.bool():  #578 (line in Coconut source)
            n = _coconut_sentinel  #578 (line in Coconut source)
            _coconut_case_item_31 = todo[0]  # pyright: ignore[reportGeneralTypeIssues]  #578 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_31, Number)  #578 (line in Coconut source)
            _coconut_case_rest_12 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #578 (line in Coconut source)
            return (EventScalar(_written(None, "", n), IntTag(), PlainNoTag(), nothing), _coconut_case_rest_12)  #578 (line in Coconut source)
# an event that ends a collection
        if _coconut.isinstance(todo, _coconut.abc.Sequence) and not _coconut.isinstance(todo, (_coconut.str, _coconut.bytes)) and _coconut.len(todo) == 2:  #580 (line in Coconut source)
            event = _coconut_sentinel  #580 (line in Coconut source)
            _coconut_case_rest_13 = todo[1]  # pyright: ignore[reportGeneralTypeIssues]  #580 (line in Coconut source)
            return (T.cast(Event, event), _coconut_case_rest_13)  #580 (line in Coconut source)


        raise _coconut.NotImplementedError  #567 (line in Coconut source)
else:  #567 (line in Coconut source)
    @_coconut_match_params('2 style, todo', {"style": 'StringStyle', "todo": '_Todo', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[Event, _Todo])]'})  #567 (line in Coconut source)
    def _next_event(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #567 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #567 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #567 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #567 (line in Coconut source)
        if not _coconut_match_check_9:  #569 (line in Coconut source)
            if _coconut_match_args_len == 2:  #569 (line in Coconut source)
                if _coconut_match_args[1] is None:  #569 (line in Coconut source)
                    if not _coconut_match_kwargs:  #569 (line in Coconut source)
                        _coconut_match_check_9 = True  #569 (line in Coconut source)
            if _coconut_match_check_9:  #569 (line in Coconut source)

                return None  #569 (line in Coconut source)

        if not _coconut_match_check_9:  #570 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("style" not in _coconut_match_kwargs):  #570 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_args[0]  #570 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1]  #570 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_98, _coconut.list) or _coconut.isinstance(_coconut_match_temp_98, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_98) == 2):  #570 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_temp_98[0]  #570 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_98[1]  #570 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_99, String):  #570 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_99, String, 'String', 1)  # type: _coconut_matched_fields  #570 (line in Coconut source)
                        if _coconut_match_temp_100 is not None:  #570 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_100[0]  #570 (line in Coconut source)
                            if not _coconut_match_kwargs:  #570 (line in Coconut source)
                                _coconut_match_check_9 = True  #570 (line in Coconut source)
            if _coconut_match_check_9:  #570 (line in Coconut source)
                style = _coconut_match_set_name_style  #570 (line in Coconut source)
                text = _coconut_match_set_name_text  #570 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #570 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_98, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_98, _coconut.str_like_types)):  #570 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_event:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #570 (line in Coconut source)

                return (stringScalar(style, nothing, text), rest)  #570 (line in Coconut source)

        if not _coconut_match_check_9:  #571 (line in Coconut source)
            if not TYPE_CHECKING:  #571 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 2 else -1  #571 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #571 (line in Coconut source)
                if _coconut_match_args_len == 2:  #571 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[1]  #571 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_101, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_101, _coconut.list) or _coconut.isinstance(_coconut_match_temp_101, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_101) == 2):  #571 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut_match_temp_101[0]  #571 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_101[1]  #571 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_102, Array):  #571 (line in Coconut source)
                            _coconut_match_temp_103 = _coconut_match_fields(_coconut_match_temp_102, Array, 'Array', 1)  # type: _coconut_matched_fields  #571 (line in Coconut source)
                            if _coconut_match_temp_103 is not None:  #571 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_103[0]  #571 (line in Coconut source)
                                if not _coconut_match_kwargs:  #571 (line in Coconut source)
                                    _coconut_match_check_9 = True  #571 (line in Coconut source)
                if _coconut_match_check_9:  #571 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #571 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #571 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_101, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_101, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_101, _coconut.str_like_types)):  #571 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_event:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #571 (line in Coconut source)

                    return (EventSequenceStart(NoTag(), AnySequence(), nothing), _before(elems, (EventSequenceEnd(), rest)))  #572 (line in Coconut source)

        if not _coconut_match_check_9:  #573 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #573 (line in Coconut source)
                if _coconut_match_args_len == 2:  #573 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_args[1]  #573 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_104, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_104, _coconut.list) or _coconut.isinstance(_coconut_match_temp_104, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_104) == 2):  #573 (line in Coconut source)
                        _coconut_match_temp_105 = _coconut_match_temp_104[0]  #573 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_104[1]  #573 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_105, Object):  #573 (line in Coconut source)
                            _coconut_match_temp_106 = _coconut_match_fields(_coconut_match_temp_105, Object, 'Object', 1)  # type: _coconut_matched_fields  #573 (line in Coconut source)
                            if _coconut_match_temp_106 is not None:  #573 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_106[0]  #573 (line in Coconut source)
                                if not _coconut_match_kwargs:  #573 (line in Coconut source)
                                    _coconut_match_check_9 = True  #573 (line in Coconut source)
                if _coconut_match_check_9:  #573 (line in Coconut source)
                    items = _coconut_match_set_name_items  #573 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #573 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_104, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_104, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_104, _coconut.str_like_types)):  #573 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_event:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #573 (line in Coconut source)

                    fields = [part for key, value in items.items() for part in (String(key), value)]  #574 (line in Coconut source)
                    return (EventMappingStart(NoTag(), AnyMapping(), nothing), _before(fields, (EventMappingEnd(), rest)))  #575 (line in Coconut source)

        if not _coconut_match_check_9:  #576 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #576 (line in Coconut source)
                if _coconut_match_args_len == 2:  #576 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1]  #576 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list) or _coconut.isinstance(_coconut_match_temp_107, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_107) == 2):  #576 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_match_temp_107[0]  #576 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_107[1]  #576 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_108, Null):  #576 (line in Coconut source)
                            _coconut_match_temp_109 = _coconut_match_fields(_coconut_match_temp_108, Null, 'Null', 0)  # type: _coconut_matched_fields  #576 (line in Coconut source)
                            if _coconut_match_temp_109 is not None:  #576 (line in Coconut source)
                                if not _coconut_match_kwargs:  #576 (line in Coconut source)
                                    _coconut_match_check_9 = True  #576 (line in Coconut source)
                if _coconut_match_check_9:  #576 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #576 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_107, _coconut.str_like_types)):  #576 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_event:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #576 (line in Coconut source)

                    return (EventScalar("null", NullTag(), PlainNoTag(), nothing), rest)  #576 (line in Coconut source)

        if not _coconut_match_check_9:  #577 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #577 (line in Coconut source)
                if _coconut_match_args_len == 2:  #577 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_args[1]  #577 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list) or _coconut.isinstance(_coconut_match_temp_110, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_110) == 2):  #577 (line in Coconut source)
                        _coconut_match_temp_111 = _coconut_match_temp_110[0]  #577 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_110[1]  #577 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_111, Bool):  #577 (line in Coconut source)
                            _coconut_match_temp_112 = _coconut_match_fields(_coconut_match_temp_111, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #577 (line in Coconut source)
                            if _coconut_match_temp_112 is not None:  #577 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_112[0]  #577 (line in Coconut source)
                                if not _coconut_match_kwargs:  #577 (line in Coconut source)
                                    _coconut_match_check_9 = True  #577 (line in Coconut source)
                if _coconut_match_check_9:  #577 (line in Coconut source)
                    b = _coconut_match_set_name_b  #577 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #577 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_110, _coconut.str_like_types)):  #577 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_event:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #577 (line in Coconut source)

                    return (EventScalar("true" if b else "false", BoolTag(), PlainNoTag(), nothing), rest)  #577 (line in Coconut source)

        if not _coconut_match_check_9:  #578 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #578 (line in Coconut source)
                if _coconut_match_args_len == 2:  #578 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[1]  #578 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_113, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_113, _coconut.list) or _coconut.isinstance(_coconut_match_temp_113, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_113) == 2):  #578 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_113[0]  #578 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_temp_113[0]  #578 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_113[1]  #578 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_114, Number):  #578 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_fields(_coconut_match_temp_114, Number, 'Number', 1)  # type: _coconut_matched_fields  #578 (line in Coconut source)
                            if _coconut_match_temp_115 is not None:  #578 (line in Coconut source)
                                if not _coconut_match_kwargs:  #578 (line in Coconut source)
                                    _coconut_match_check_9 = True  #578 (line in Coconut source)
                if _coconut_match_check_9:  #578 (line in Coconut source)
                    n = _coconut_match_set_name_n  #578 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #578 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_113, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_113, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_113, _coconut.str_like_types)):  #578 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_event:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #578 (line in Coconut source)

                    return (EventScalar(_written(None, "", n), IntTag(), PlainNoTag(), nothing), rest)  #578 (line in Coconut source)


        if not _coconut_match_check_9:  #580 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #580 (line in Coconut source)
                if _coconut_match_args_len == 2:  #580 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[1]  #580 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_116, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_116, _coconut.list) or _coconut.isinstance(_coconut_match_temp_116, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_116) == 2):  #580 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_116[0]  #580 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_116[1]  #580 (line in Coconut source)
                        if not _coconut_match_kwargs:  #580 (line in Coconut source)
                            _coconut_match_check_9 = True  #580 (line in Coconut source)
                if _coconut_match_check_9:  #580 (line in Coconut source)
                    event = _coconut_match_set_name_event  #580 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #580 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_116, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_116, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_116, _coconut.str_like_types)):  #580 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_event:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #580 (line in Coconut source)

                    return (T.cast(Event, event), rest)  #580 (line in Coconut source)



        if _coconut_match_check_9 is False:  #567 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_event:', _coconut_match_args, _coconut_match_kwargs)  #567 (line in Coconut source)




def _before(values: _coconut.typing.Sequence[Value], rest: _Todo) -> _Todo:  #583 (line in Coconut source)
    return reduce((lambda after, value: (value, after)), reversed(values), rest)  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before)  #583 (line in Coconut source)


__all__ = [  #586 (line in Coconut source)
    "ParseException",  #587 (line in Coconut source)
    "NonScalarKey",  #588 (line in Coconut source)
    "UnknownAlias",  #589 (line in Coconut source)
    "UnexpectedEvent",  #590 (line in Coconut source)
    "InvalidYaml",  #591 (line in Coconut source)
    "MultipleDocuments",  #592 (line in Coconut source)
    "AesonException",  #593 (line in Coconut source)
    "OtherParseException",  #594 (line in Coconut source)
    "NonStringKey",  #595 (line in Coconut source)
    "NonStringKeyAlias",  #596 (line in Coconut source)
    "CyclicIncludes",  #597 (line in Coconut source)
    "LoadSettingsException",  #598 (line in Coconut source)
    "prettyPrintParseException",  #599 (line in Coconut source)
    "Warning",  #600 (line in Coconut source)
    "DuplicateKey",  #601 (line in Coconut source)
    "decodeHelper",  #602 (line in Coconut source)
    "decodeHelper_",  #603 (line in Coconut source)
    "decodeAllHelper",  #604 (line in Coconut source)
    "decodeAllHelper_",  #605 (line in Coconut source)
    "textToValue",  #606 (line in Coconut source)
    "textToScientific",  #607 (line in Coconut source)
    "stringScalar",  #608 (line in Coconut source)
    "StringStyle",  #609 (line in Coconut source)
    "defaultStringStyle",  #610 (line in Coconut source)
    "isSpecialString",  #611 (line in Coconut source)
    "specialStrings",  #612 (line in Coconut source)
    "isNumeric",  #613 (line in Coconut source)
    "objToStream",  #614 (line in Coconut source)
    "objToEvents"]  #615 (line in Coconut source)
